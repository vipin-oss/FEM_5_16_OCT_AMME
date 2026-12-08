"""WP6g figure scope, labels, frozen-voltage and unchanged-result checks."""
import csv, re, subprocess, math
from pathlib import Path
body=Path('wp6b_body.tex').read_text()
figs=re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',body)
expected=['figures/Fig1_model_schematic.pdf','figures/Fig2_mesh_convergence.pdf','figures/Fig11_mms.pdf','figures/Fig3_p3_linearity.pdf','figures/Fig4_voltages_decomposition.pdf','figures/Fig9_root_constraint_and_span.pdf']
assert len(figs)==9 and all(figs.count(x)==1 for x in expected)
assert not any('Fig5_solved_fields' in x for x in figs)
assert all(Path(f).is_file() for f in figs)
assert len(re.findall(r'% WP6g figure insertion begin',body))==6
assert 'Appendix~\\ref{app:' not in body
assert r'C/m^2}$\space{}' in body and r'$\alpha_1=21.8\times10^{-6}$\ and' in body
assert 'omitted transverse expansion\\n(counterfactual)' in Path('program/figure_code/make_figures.py').read_text()
base=list(csv.DictReader(open('program/verification/results_baseline/voltages_all.csv')))
screen=list(csv.DictReader(open('results_wp2/confinement_screen.csv')))
for case in 'AE':
 for label,thermal in [('full beta','full'),('simpl. beta','omit_y_counterfactual')]:
  x=next(float(r['V_volt']) for r in base if r['model']=='BFS classical clamp, '+label and r['case']==case and r['nx']=='80')
  y=next(float(r['V']) for r in screen if r['mode']=='strain' and r['thermal']==thermal and r['case']==case and r['nx']=='80')
  assert math.isclose(x,y,rel_tol=1e-9,abs_tol=1e-12)
  if case=='A':assert x<0
m=list(csv.DictReader(open('program/verification/results_wp3/mms.csv')))
for order,expect in [('1',(2.019,1.001,2.156,1.968)),('2',(2.976,2.008,2.979,1.962))]:
 r=next(r for r in m if r['n']=='32' and r['potential_order']==order)
 for key,want in zip(('rate_phi_L2','rate_phi_H1seminorm','rate_u_L2','rate_u_H1seminorm'),expect):assert abs(float(r[key])-want)<0.00051
print('PASS nine existing figures, six audited additions, Fig5 excluded, unchanged result body and paths')
print('PASS 80x40 full/counterfactual voltages, negative Case A and MMS rates')
