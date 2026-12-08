"""One-at-a-time +/-10% sensitivity, 80x40 plane-strain classical BFS.
Each sample is an independent Case A and E solve; Case D is analytical.
"""
import csv
from pathlib import Path
import tpfem as t
keys=('C11','C12','C13','C33','e31','e33','k33','a1','a3','p3')
path=Path('results_wp8/oat_sensitivity_80x40.csv')
with path.open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['nx','nz','parameter','factor','value','V_A','V_E','V_D','screening_ratio'])
 for key in keys:
  for factor in (.9,1.1):
   m=dict(t.MAT);m[key]*=factor
   a=t.solve_bfs(80,40,mat=m)['V'];e=t.solve_bfs(80,40,mat=m,pyro=False)['V']
   d=m['p3']*t.DT*t.H/(2*m['k33']);ratio=(a-e)/d
   w.writerow([80,40,key,factor,m[key],a,e,d,ratio]);f.flush()
   print(key,factor,'A',a,'E',e,'ratio',ratio,flush=True)
   if a>=0:raise SystemExit('STOP: total-voltage sign changed; no manuscript result added.')
