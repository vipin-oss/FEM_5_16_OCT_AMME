"""WP7 checks: archived CSVs against the manuscript text/table; exact identities. No FE solve (run wp7_screening.py to regenerate)."""
import csv, re
from pathlib import Path
rd=lambda p:list(csv.DictReader(open(p)))
body=Path('wp6b_body.tex').read_text()
VD=-3.4386472481385097
f=lambda x,n=5:f"{float(x):.{n}f}"
# 1. identities
i=rd('results_wp7/interior_formula_check.csv')[0]
assert abs(float(i['screening_formula'])-float(i['ratio_interior']))<1e-12
assert abs(float(i['V_D_times_formula'])-float(i['V_A_minus_V_E_interior']))<1e-12
n=rd('results_wp7/decomposition_nominal.csv')[0]
assert abs(float(n['V_D'])-VD)<1e-12 and abs(float(n['V_A'])-float(n['V_E'])-float(n['V_A_minus_V_E']))<1e-15
# 2. table rows
def row(label,vals):
    pat=re.escape(label)+r'.*?'+r'.*?'.join(re.escape(v) for v in vals)
    assert re.search(pat,body.replace('\n',' ')),(label,vals)
row('Interior (analytical)',[f(i['V_A_minus_V_E_interior']),'+'+f(i['V_E_interior']),f(i['V_A_interior']),f(i['ratio_interior'],4)])
row('Plane strain',[f(n['V_A_minus_V_E']),'+'+f(n['V_E']),f(n['V_A']),f(n['screening_ratio'],4)])
for r in rd('results_wp7/width3d_decomposition.csv'):
    if r['W_over_h'] in ('30.0','40.0','100.0'):
        e=float(r['V_E_secondary']); row('$W/h='+str(int(float(r['W_over_h'])))+'$',[f(r['V_A_minus_V_E']),('+' if e>0 else '')+f(e),f(r['V_A']),f(r['screening_ratio'],4)])
# 3. quoted numbers
for r in rd('results_wp7/span_sweep.csv'): assert f(r['screening_ratio'],4) in body
lam=rd('results_wp7/lambda_sweep.csv'); assert f(lam[0]['screening_ratio'],4) in body and f(lam[-1]['screening_ratio'],4) in body
pz=rd('results_wp7/piezo_screening.csv')
for model,lo_hi in (('plane_strain',None),('3D_W_h_40',None)):
    v=[float(x['screening_ratio']) for x in pz if x['model']==model]; assert f(min(v),4) in body and f(max(v),4) in body,(model,min(v),max(v))
v=[float(x['interior_formula_ratio']) for x in pz if x['model']=='plane_strain']; assert f(min(v),4) in body and f(max(v),4) in body
# Scope the aggregate to all screening datasets, including both resolutions.
allr=[float(r['screening_ratio']) for path in (
 'results_wp7/piezo_screening.csv','results_wp7/lambda_sweep.csv',
 'results_wp7/span_sweep.csv','results_wp7/width3d_decomposition.csv',
 'results_wp7/decomposition_nominal.csv','results_wp8/restraint_e31_preflight.csv',
 'results_wp8/restraint_e31_80x40.csv','results_wp8/restraint_e33_80x40.csv',
 'results_wp8/loading_profiles.csv') for r in rd(path)]
allr += [float(i['ratio_interior'])] + [float(r['interior_formula_ratio']) for r in pz if r['interior_formula_ratio']]
allr += [(float(r['V_A'])-float(r['V_E']))/float(r['V_D']) for r in rd('results_wp7/thickness_scaling.csv')]
lo,hi=f(min(allr),4),f(max(allr),4)
assert (lo,hi)==('0.3992','0.5373'),(lo,hi)
assert lo in body and hi in body
for path in ('abstract.tex','highlight.tex'):
 text=Path(path).read_text();assert lo in text and hi in text,path

part=[float(x['V_A_minus_V_E']) for x in pz]; assert -1.85<=min(part) and max(part)<=-1.44
for r in rd('results_wp7/thickness_scaling.csv'): assert f(r['V_A']) in body
th=rd('results_wp7/thickness_scaling.csv'); assert max(abs(float(r['V_A_per_h'])-float(th[0]['V_A_per_h'])) for r in th)<1e-9
print('PASS WP7: identities, table transcription, quoted ranges and thickness scaling')
