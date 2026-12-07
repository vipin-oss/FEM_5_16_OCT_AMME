"""Element free-block exact states and decoupled manufactured-solution diagnostic."""
import csv
import numpy as np
import width3d as w
import tpfem as t
import mms_coupled_diagnostic_source as m
from pathlib import Path
out=Path('results_width_refinement'); out.mkdir(exist_ok=True)
C,e,k,beta,p=w.tensors('A','full'); alpha=np.array([t.MAT['a1'],t.MAT['a1'],t.MAT['a3'],0,0,0]); dT=10.; dims=np.array([.002,.003,.001]); coords=w.CORN*dims
# Homogeneous free block, D=0, sigma=0: E=-(k+e C^-1 e^T)^-1 (p+e alpha) dT.
E=-np.linalg.solve(k+e@np.linalg.solve(C,e.T),(p+e@alpha)*dT)
strain=alpha*dT+np.linalg.solve(C,e.T@E)
# Voigt engineering shear: u_i = symmetric tensor epsilon_ij x_j.
eps=np.array([[strain[0],strain[5]/2,strain[4]/2],[strain[5]/2,strain[1],strain[3]/2],[strain[4]/2,strain[3]/2,strain[2]]])
q=np.r_[(coords@eps.T).ravel(),-coords@E]
K,f,_=w.elem(*dims,'A','full'); residual=K@q-dT*f
scale=np.linalg.norm(K@q)+np.linalg.norm(dT*f)
sigma=C@(strain-alpha*dT)-e.T@E
D=e@strain+k@E+p*dT
p2=e@alpha
print('free block p1 C/m2K',p,'p2 e@alpha C/m2K',p2,'p1+p2',p+p2)
print('free block E V/m',E,'sigma norm Pa',np.linalg.norm(sigma),'D norm C/m2',np.linalg.norm(D),'element residual relative',np.linalg.norm(residual)/scale)
assert np.linalg.norm(residual)/scale < 1e-12
# decoupled e=0: exact stress-free expansion, E=0; phi=0, mechanical equilibrium.
orig=w.tensors
def dec(case,red):
 C,e,k,b,p=orig(case,red);return C,np.zeros_like(e),k,b,np.zeros_like(p)
w.tensors=dec
try: K0,f0,_=w.elem(*dims,'E','full')
finally: w.tensors=orig
q0=np.r_[(coords*(alpha[:3]*dT)).ravel(),np.zeros(8)]
r0=K0@q0-dT*f0
rel=np.linalg.norm(r0)/(np.linalg.norm(K0@q0)+np.linalg.norm(dT*f0))
print('e=0 free thermoelastic uniform deltaT affine exact element residual relative',rel)
assert rel<1e-12
m.e[:]=0
with (out/'mms_e0.csv').open('w',newline='') as f:
 wr=csv.writer(f);wr.writerow(['potential_order','n','ndof','u_L2','u_H1','phi_L2','phi_H1','mechanical_energy','electric_energy','u_L2_rate','u_H1_rate'])
 for order in (1,2):
  prev=None
  for n in (16,32):
   err,nd=m.solve(n,order);rates=['',''] if prev is None else np.log2(prev[:2]/err[:2]);wr.writerow([order,n,nd,*err,*rates]);f.flush();print('MMS',order,n,err,'rates',rates,flush=True);prev=err
