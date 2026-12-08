"""Check the 80x40 one-at-a-time sweep and all manuscript extrema."""
import csv,math
from pathlib import Path
import tpfem as t
r=list(csv.DictReader(open('results_wp8/oat_sensitivity_80x40.csv',newline='')))
keys=('C11','C12','C13','C33','e31','e33','k33','a1','a3','p3')
assert len(r)==20 and {(x['parameter'],float(x['factor'])) for x in r}=={(k,f) for k in keys for f in (.9,1.1)}
for x in r:
 assert x['nx']=='80' and x['nz']=='40' and float(x['V_A'])<0
 assert math.isclose(float(x['value']),t.MAT[x['parameter']]*float(x['factor']),rel_tol=1e-12)
 assert math.isclose((float(x['V_A'])-float(x['V_E']))/float(x['V_D']),float(x['screening_ratio']),rel_tol=1e-12)
for x in r:
 if x['parameter']=='e33' and float(x['factor'])==.9:
  m=dict(t.MAT);m['e33']*=.9
  assert math.isclose(t.solve_bfs(80,40,mat=m)['V'],float(x['V_A']),rel_tol=1e-9)
  assert math.isclose(t.solve_bfs(80,40,mat=m,pyro=False)['V'],float(x['V_E']),rel_tol=1e-9)
s=Path('wp6b_body.tex').read_text()
for key,n in [('V_A',5),('screening_ratio',4)]:
 for func in (min,max):assert f'{func(float(x[key]) for x in r):.{n}f}' in s
assert Path('results_wp8/oat_tornado.pdf').is_file()
print('PASS 20 OAT cases, screening identity, sampled extrema, negative Case A, recomputed e33 point')
