"""Preliminary 16x8 combined local-restraint and e31 sweep; not a convergence study."""
import csv
from pathlib import Path
import tpfem as t
import confinement as c
out=Path('results_wp8');out.mkdir(exist_ok=True)
original=t.MAT['e31'];vd=t.MAT['p3']*t.DT*t.H/(2*t.MAT['k33']);rows=[]
try:
 for lam in (0.,.2,.4,.6,.8,1.):
  for e31 in (-1.3,-.7,-.1):
   t.MAT['e31']=e31
   a=c.local_fe(16,8,'A','full',lam);e=c.local_fe(16,8,'E','full',lam)
   rows.append([16,8,lam,e31,a,e,vd,(a-e)/vd])
finally:t.MAT['e31']=original
with (out/'restraint_e31_preflight.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator="\n");w.writerow(['nx','nz','lambda','e31_C_m2','V_A_V','V_E_V','V_D_V','screening_ratio']);w.writerows(rows)
print('points',len(rows),'ratio range',min(r[-1] for r in rows),max(r[-1] for r in rows),'case A max',max(r[4] for r in rows))
