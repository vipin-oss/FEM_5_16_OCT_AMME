"""Joint local-restraint/e31 screening sweep on the 80x40 classical BFS mesh.
Run from repository root; writes individual solved voltages, not interpolants.
"""
import csv
from pathlib import Path
import tpfem as t
import confinement as cf

OUT=Path('results_wp8/restraint_e31_80x40.csv')
vd=t.MAT['p3']*t.DT*t.H/(2*t.MAT['k33'])
initial=t.MAT['e31']
with OUT.open('w',newline='') as f:
 writer=csv.writer(f,lineterminator='\n')
 writer.writerow(['nx','nz','lambda','e31_C_m2','V_A_V','V_E_V','V_D_V','screening_ratio'])
 try:
  for lam in (0.,.2,.4,.6,.8,1.):
   for e31 in (-1.3,-.7,-.1):
    t.MAT['e31']=e31
    a=cf.local_fe(80,40,'A','full',lam)
    e=cf.local_fe(80,40,'E','full',lam)
    ratio=(a-e)/vd
    writer.writerow([80,40,lam,e31,a,e,vd,ratio]);f.flush()
    print('lambda',lam,'e31',e31,'A',a,'E',e,'ratio',ratio,flush=True)
    if a>=0:raise RuntimeError('STOP: total Case A is non-negative')
 finally:t.MAT['e31']=initial
