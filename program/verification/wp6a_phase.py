"""Case E alpha-basis FE solves, full contraction, finite-width and 2D limits.
Output units alpha in 1e-6/K, voltages V. Serial; no random seed.
Run from repository root. Rows saved immediately after each solved case.
"""
import csv, sys
from pathlib import Path
import numpy as np
import tpfem as t
import confinement as c
import width3d_graded_check as g
out=Path('results_wp6a');out.mkdir(exist_ok=True)
rows=[]; original=t.MAT.copy()
configs=[('basis_a',1.,0.),('basis_b',0.,1.),('nominal',21.8,-4.3)]
fields=['model','width_h','level','case','alpha1_micro_per_K','alpha3_micro_per_K','V','nx','ny','nz','ndof','scaled_relative_residual','half_symmetry']
def save(row):
 rows.append(row)
 with (out/'phase_solves.csv').open('w',newline='') as f:
  wr=csv.writer(f,lineterminator='\n');wr.writerow(fields);wr.writerows(rows)
 print('SOLVED',row,flush=True)
try:
 for width in (1,5,20,40,50,100):
  for level in (1,2):
   for name,a,b in configs:
    t.MAT.update(a1=a*1e-6,a3=b*1e-6)
    # level-2 mesh is symmetric with a center node; level-1 uses full domain.
    half=(level==2)
    r=next(x for x in g.solve(width,level,half=half) if x[7]=='E' and x[8]=='full')
    assert r[11]<1e-8, (width,level,name,r[11])
    save(['3D',width,level,name,a,b,r[9],r[2],r[3],r[4],r[10],r[11],half])
   x,y,z=rows[-3:]; residual=float(z[6])-21.8*float(x[6])+4.3*float(y[6]);print('LINEARITY',width,level,residual,flush=True);assert abs(residual)<1e-10
 for lam,label in [(1.,'plane_strain'),(0.,'plane_stress')]:
  for name,a,b in configs:
   mat=dict(original,a1=a*1e-6,a3=b*1e-6)
   eq=c.reduced_material(mat,'E','full',lam)
   r=t.solve_bfs(80,40,mat=eq,bmode='simplified',clamp='classical')
   save([label,'',2,name,a,b,r['V'],80,'',40,'','',''])
  x,y,z=rows[-3:];residual=float(z[6])-21.8*float(x[6])+4.3*float(y[6]);print('LINEARITY',label,residual,flush=True);assert abs(residual)<1e-10
finally:t.MAT.clear();t.MAT.update(original)
