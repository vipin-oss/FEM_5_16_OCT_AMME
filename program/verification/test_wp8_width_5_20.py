"""Compare new width solves to independently archived full-width records."""
import csv
import numpy as np
rows=list(csv.DictReader(open('results_wp8/width_5_20.csv')))
old=list(csv.DictReader(open('program/verification/results_wp2/width_3d.csv')))
assert len(rows)==4
text=open('wp6b_body.tex').read()
for r in rows:
 width=int(r['width_h']);nx=int(r['nx']);nz=int(r['nz']);ny=int(r['ny']);a=float(r['V_A_V']);e=float(r['V_E_V']);D=float(r['V_D_V'])
 assert a<0 and abs(float(r['residual_A']))<1e-9 and abs(float(r['residual_E']))<1e-9
 np.testing.assert_allclose((a-e)/D,float(r['screening_ratio']),rtol=1e-12)
 for case,v in [('A',a),('E',e)]:
  match=next(x for x in old if int(x['width_h'])==width and int(x['nx'])==nx and int(x['ny'])==ny and int(x['nz'])==nz and x['case']==case and x['reduction']=='full')
  np.testing.assert_allclose(v,float(match['V']),rtol=1e-8,atol=1e-10)
 for v in (a,e,float(r['screening_ratio'])): assert f'{v:.4f}' in text
print('PASS 3D width archived reproducibility, decomposition, sign, residual and table')
