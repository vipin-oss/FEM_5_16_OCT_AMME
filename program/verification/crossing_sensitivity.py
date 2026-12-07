"""Case E sensitivity: 3D level-1 solves; alpha3 SE from four-point OLS.
Piecewise linear root estimates are exploratory, not solved roots or bounds.
"""
import csv, numpy as np
import tpfem as t
import width3d_graded_check as g
from pathlib import Path
out=Path('results_width_refinement/crossing_sensitivity.csv')
src=np.genfromtxt('program/verification/lattice_source.csv',delimiter=',',names=True)
T=np.array([298.,303.,323.,343.]); c=np.array([4.0373,4.0371,4.0375,4.0363]); x=T-T.mean(); X=np.column_stack([np.ones(4),x]); b=np.linalg.lstsq(X,c,rcond=None)[0]; r=c-X@b
se=np.sqrt((r@r)/2/(x@x))/c.mean()*1e6
base=t.MAT['a3']*1e6
print('alpha3_nominal_micro',base,'four_point_linear_OLS_SE_micro',se,flush=True)
rows=[]
for delta in [0.,-se,se]:
 t.MAT['a3']=(base+delta)*1e-6
 for width in ([37.,38.,39.] if delta==0 else [20.,22.,23.,24.,25.,26.,30.,40.,50.,80.,90.,100.]):
  res=g.solve(width,1,half=False)
  row=next(r for r in res if r[7]=='E' and r[8]=='full')
  rows.append([delta,base+delta,se,*row]);print(rows[-1],flush=True)
  with out.open('w',newline='') as f:
   wr=csv.writer(f);wr.writerow(['delta_alpha3_micro_K','alpha3_micro_K','se_micro_K','width_h','level','nx','ny','nz','min_dy_h','max_dy_h','case','reduction','V','ndof','scaled_relative_residual']);wr.writerows(rows)
t.MAT['a3']=base*1e-6
