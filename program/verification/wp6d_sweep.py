"""Independent alpha-basis and nominal solves for each e31 and mesh.
No interpolation of e31 or reuse of solved FE fields.
"""
import csv
from pathlib import Path
import numpy as np
import tpfem as t
import confinement as c
import width3d_graded_check as g
out=Path('results_wp6d');out.mkdir(exist_ok=True)
rows=[]; original=t.MAT.copy()
fields=['model','e31_C_m2','e33_C_m2','width_h','level','load','alpha1_micro_per_K','alpha3_micro_per_K','V','nx','ny','nz','scaled_relative_residual','half_symmetry']
def save(row):
 rows.append(row)
 with (out/'basis_solves.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(fields);w.writerows(rows)
 print('SOLVED',row,flush=True)
try:
 for e31 in (-1.3,-.7,-.1):
  for width in (5,20,40,100):
   for level in (1,2):
    for load,a1,a3 in [('basis_a',1.,0.),('basis_b',0.,1.),('nominal',21.8,-4.3)]:
     t.MAT.update(e31=e31,e33=6.7,a1=a1*1e-6,a3=a3*1e-6)
     r=next(x for x in g.solve(width,level,half=(level==2)) if x[7]=='E' and x[8]=='full')
     assert r[11]<1e-8
     save(['3D',e31,6.7,width,level,load,a1,a3,r[9],r[2],r[3],r[4],r[11],level==2])
   
  for load,a1,a3 in [('basis_a',1.,0.),('basis_b',0.,1.),('nominal',21.8,-4.3)]:
   t.MAT.update(e31=e31,e33=6.7,a1=a1*1e-6,a3=a3*1e-6)
   eq=c.reduced_material(t.MAT,'E','full',1.)
   r=t.solve_bfs(80,40,mat=eq,bmode='simplified',clamp='classical')
   save(['plane_strain',e31,6.7,'','',load,a1,a3,r['V'],80,'',40,'',''])
finally:
 t.MAT.clear();t.MAT.update(original)
