"""Candidate F-based slope contour: conditional shape, not manuscript evidence.

Full paired residual covariance is used as a plug-in shape. Its uncertainty is
not accounted for by 2*F(2,2); coverage is not established for that plug-in.
"""
import csv
from pathlib import Path
import numpy as np
from scipy.stats import f
import tpfem as t

r=list(csv.DictReader((Path(__file__).parent/'lattice_source.csv').open()))[:4]
temp=np.array([float(x['T_K']) for x in r]); y=np.array([[float(x['a_A']),float(x['c_A'])] for x in r]); x=temp-temp.mean(); X=np.column_stack((np.ones(len(x)),x)); b=np.linalg.lstsq(X,y,rcond=None)[0]; residual=y-X@b
normal=np.diag(1e6/y.mean(axis=0)); nu=len(x)-2
slope=normal@b[1]; cov=normal@(residual.T@residual/(nu*(x@x)))@normal
threshold=2*f.ppf(.95,2,nu)
def voltage(a1,a3):
 mat=dict(t.MAT,a1=a1*1e-6,a3=a3*1e-6)
 return t.solve_bfs(48,24,mat=mat,pyro=False,clamp='classical')['V']
coef=np.array([voltage(1,0),voltage(0,1)])
center=coef@slope; radius=np.sqrt(threshold*(coef@cov@coef)); low,high=center-radius,center+radius
print('nu',nu,'threshold',threshold,'slope',slope,'cov',cov.tolist(),'voltage coefficient',coef,'min max',low,high)
path=Path('results_width_refinement/ellipse_38.csv'); angles=np.linspace(0,2*np.pi,721); eig,U=np.linalg.eigh(cov); xy=slope[:,None]+U@np.diag(np.sqrt(eig*threshold))@np.array([np.cos(angles),np.sin(angles)])
with path.open('w',newline='') as out:
 wr=csv.writer(out);wr.writerow(['alpha1_micro_per_K','alpha3_micro_per_K','case_E_plane_strain_V']);wr.writerows(np.column_stack((xy.T,coef@xy)))
