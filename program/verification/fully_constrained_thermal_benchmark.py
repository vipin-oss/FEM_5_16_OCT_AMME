"""e=0 uniform-temperature, fully constrained 3D beam: analytic face reactions.
All displacement DOFs fixed, phi=0. This is NOT a root-only cantilever.
"""
import csv
from pathlib import Path
import numpy as np
import tpfem as t
import width3d as w
C,e,k,beta,p=w.tensors('E','full')
alpha=np.array([t.MAT['a1'],t.MAT['a1'],t.MAT['a3'],0.,0.,0.]); dT=10.
dims=np.array([t.L,5*t.H,t.H]); orig=w.tensors
def dec(case,red):
 C,e,k,b,p=orig(case,red);return C,np.zeros_like(e),k,b,np.zeros_like(p)
w.tensors=dec
try: K,f0,_=w.elem(*dims,'E','full')
finally: w.tensors=orig
# u=0 and phi=0 throughout. Reaction = Kq-f = -f.
r=(-dT*f0[:24]).reshape(8,3)
sigma=-C@alpha*dT
area=np.array([dims[1]*dims[2],dims[0]*dims[2],dims[0]*dims[1]])
rows=[]
for axis in range(3):
 for side in (0,1):
  actual=r[w.CORN[:,axis]==side,axis].sum(); exact=sigma[axis]*area[axis]*(2*side-1)
  rel=abs(actual-exact)/abs(exact)
  rows.append([axis,side,sigma[axis],exact,actual,rel]);print('axis side stress_Pa expected_reaction_N actual_reaction_N relative_error',rows[-1]);assert rel<1e-12
assert np.linalg.norm(r.sum(axis=0))<1e-15
out=Path('results_width_refinement/fully_constrained_thermal.csv')
with out.open('w',newline='') as f:
 wr=csv.writer(f);wr.writerow(['axis','side','stress_Pa','analytic_face_reaction_N','FE_face_reaction_N','relative_error']);wr.writerows(rows)
