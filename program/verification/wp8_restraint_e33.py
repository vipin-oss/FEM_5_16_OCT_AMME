"""Joint local-restraint/e33 screening sweep; 80x40 BFS classical root."""
import csv
from pathlib import Path
import tpfem as t
import confinement as cf
out=Path('results_wp8/restraint_e33_80x40.csv')
vd=t.MAT['p3']*t.DT*t.H/(2*t.MAT['k33']);initial=t.MAT['e33']
with out.open('w',newline='') as f:
 writer=csv.writer(f,lineterminator='\n');writer.writerow(['nx','nz','lambda','e33_C_m2','V_A_V','V_E_V','V_D_V','screening_ratio'])
 try:
  for lam in (0.,.2,.4,.6,.8,1.):
   for e33 in (6.4,6.7,7.0):
    t.MAT['e33']=e33
    a=cf.local_fe(80,40,'A','full',lam);e=cf.local_fe(80,40,'E','full',lam)
    ratio=(a-e)/vd;writer.writerow([80,40,lam,e33,a,e,vd,ratio]);f.flush()
    print('lambda',lam,'e33',e33,'A',a,'E',e,'ratio',ratio,flush=True)
    if a>=0:raise RuntimeError('STOP: total Case A is non-negative')
 finally:t.MAT['e33']=initial
