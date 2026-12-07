"""Check selected manuscript numeric transcriptions against saved outputs.
Not a complete scientific validation or a source-metadata downloader.
"""
import csv,re,math
from pathlib import Path
root=Path('.')
def rows(path):
 with (root/path).open(newline='') as f:return list(csv.DictReader(f))
def near(actual,printed,tol):
 assert abs(float(actual)-printed)<=tol,(actual,printed,tol)
body=(root/'wp6b_body.tex').read_text()
intro=body.split('\\section{Introduction}',1)[1].split('\\section{Formulation}',1)[0]
assert '[ref needed]' not in intro
cite=set(x.strip() for group in re.findall(r'\\cite\{([^}]+)\}',body) for x in group.split(','))
assert {'Zgonik1994','Nakatani2016','EklundKarttunen2023','Pouladkhan2021','Yang2005'} <= cite
print('PASS original five cited keys and removed Introduction reference placeholder')
for width,E,A in [(30,-.05011,-1.62468),(40,.00372,-1.59744),(50,.03953,-1.57933),(100,.11438,-1.54147)]:
 r=rows(f'results_width_refinement/width_{width}_level_2.csv')
 for case,expected in [('E',E),('A',A)]:near(next(x['V'] for x in r if x['case']==case and x['reduction']=='full'),expected,.0000051)
print('PASS width table E/A transcription')
assert max(float(r['relative_error']) for r in rows('results_width_refinement/fully_constrained_thermal.csv'))<2.1e-16
near(max(float(r['relative_error']) for r in rows('program/verification/results_wp3/published_benchmark.csv'))*100,.295,.0001)
r=rows('program/verification/results_wp3/mms.csv')
for order,want in [('1',[2.019,1.001,2.156,1.968]),('2',[2.976,2.008,2.979,1.962])]:
 x=next(q for q in r if q['potential_order']==order and q['n']=='32')
 for k,v in zip(['rate_phi_L2','rate_phi_H1seminorm','rate_u_L2','rate_u_H1seminorm'],want):near(x[k],v,.00051)
for x in rows('results_width_refinement/mms_e0.csv'):
 if x['n']=='32':near(x['u_L2_rate'],3.956,.00051);near(x['u_H1_rate'],2.974,.00051)
print('PASS analytic constraint, published discrepancy, MMS and e=0 numeric statements')
interior=rows('results_wp6a/interior_lambda.csv')
near(interior[0]['case_E_interior_V'],-.2530,.000051);near(interior[-1]['case_E_interior_V'],.1975,.000051)
zero=min(interior,key=lambda q:abs(float(q['case_E_interior_V'])));near(zero['lambda'],.4736,.000051)
coeff=rows('results_wp6a/phase_coefficients.csv'); assert max(abs(float(q['nominal_linearity_residual_V'])) for q in coeff)<7.1e-14
mesh=rows('results_wp6a/mesh_sensitivity.csv');near(max(abs(float(q['delta_V_level2_minus_level1'])) for q in mesh),.0022,.000051)
print('PASS interior zero/endpoints, phase-map residual and mesh sensitivity')
secondary={q['quantity']:float(q['value']) for q in rows('results_wp6a/secondary_diagnostic.csv')}
for k,v in [('p1',-341),('p2',72),('total',-269)]:assert secondary[k]==v
near(secondary['nominal_p2_from_mixed_tensors'],-59,.5);near(secondary['alpha3_required_for_transcribed_p2'],15.3,.051)
print('PASS mixed-source diagnostic calculations; SI transcription separately user-confirmed')
lattice=rows('program/verification/lattice_source.csv'); assert len(lattice)==8
section=body.split('\\label{tab:lattice}',1)[1].split('\\end{table}',1)[0]
pattern=r'^\s*(\d{3})\s*&\s*([\d.]+)\((\d+)\)\s*&\s*([\d.]+)\((\d+)\)'
found=re.findall(pattern,section,re.M);assert len(found)==8
def uncertainty(value,digits):return int(digits)*10**(-len(value.split('.')[1]))
for source,(temperature,a,asu,c,csu) in zip(lattice,found):
 for actual,expect in [(source['T_K'],temperature),(source['a_A'],a),(source['c_A'],c),(source['a_SU_A'],uncertainty(a,asu)),(source['c_SU_A'],uncertainty(c,csu))]:near(actual,float(expect),1e-10)
print('PASS all 8 lattice table rows and both reported uncertainties against transcribed CSV')
print('Audit scope: selected numerical claims, not validation or full source verification.')
