"""Re-solve fields and independently recompute the recorded decay criterion."""
import csv
import numpy as np
from wp8_root_layer import profile
fields=list(csv.DictReader(open('results_wp8/root_layer_fields.csv')))
summary=list(csv.DictReader(open('results_wp8/root_layer_width.csv')))
for rec in summary:
 nx,nz=int(rec['nx']),int(rec['nz']);clamp=rec['clamp']
 sub=[r for r in fields if int(r['nx'])==nx and r['clamp']==clamp]
 assert len(sub)==nx*nz
 ez=np.array([float(r['Ez_V_per_m']) for r in sub]).reshape(nx,nz)
 np.testing.assert_allclose(ez,profile(nx,nz,clamp),rtol=1e-6,atol=.01)
 x=np.array([float(sub[i*nz]['x_over_h']) for i in range(nx)])
 iref=np.argmin(abs(x-8));delta=np.linalg.norm(ez-ez[iref],axis=1);ratio=delta/delta[0]
 bad=np.where(ratio[:iref+1]>.05)[0];width=x[bad[-1]+1]
 np.testing.assert_allclose([x[iref],width,ratio[bad[-1]+1],ratio[bad[-1]]],
   [float(rec[k]) for k in ('reference_x_over_h','width_x_over_h','relative_at_width','relative_previous')],rtol=1e-12)
 if nx==80 and clamp=='classical':
  old=np.genfromtxt('results_wp8/field_cells.csv',delimiter=',',names=True)
  for row in old:
   np.testing.assert_allclose(row['Ez_V_per_m'],ez[int(row['ix']),int(row['iz'])],rtol=1e-12,atol=1e-8)
text=open('wp6b_body.tex').read()
for rec in summary: assert f"{float(rec['width_x_over_h']):.4f}" in text
print('PASS archived field comparison, independent decay criterion and table')
