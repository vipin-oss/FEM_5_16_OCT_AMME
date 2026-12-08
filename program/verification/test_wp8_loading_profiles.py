"""Check load-profile solver outputs, superposition and manuscript transcription."""
import csv,math
from pathlib import Path
import tpfem as t
rows=list(csv.DictReader(open('results_wp8/loading_profiles.csv',newline='')))
assert len(rows)==8
for nx in ('16','32'):
 data={r['profile']:r for r in rows if r['nx']==nx}
 assert set(data)=={'linear','quadratic','uniform_aux','uniform_plus_gradient'}
 for case in ('V_A','V_E','V_D'):
  assert math.isclose(float(data['uniform_plus_gradient'][case]),float(data['linear'][case])+.5*float(data['uniform_aux'][case]),rel_tol=1e-10,abs_tol=1e-12)
 for profile,mean in [('linear',.5),('quadratic',1/3),('uniform_aux',1.),('uniform_plus_gradient',1.)]:
  r=data[profile];d=t.MAT['p3']*t.DT*t.H*mean/t.MAT['k33']
  assert math.isclose(float(r['V_D']),d,rel_tol=1e-10)
  assert math.isclose((float(r['V_A'])-float(r['V_E']))/d,float(r['screening_ratio']),rel_tol=1e-10)
  assert float(r['V_A'])<0
s=Path('wp6b_body.tex').read_text()
for r in rows:
 if r['nx']=='32' and r['profile']!='uniform_aux':assert f"{float(r['V_A']):.5f}" in s
assert Path('results_wp8/loading_profiles.pdf').is_file()
print('PASS affine profile loads, Case D analytical integration, negative total voltage and manuscript values')
