"""One-at-a-time +/-10% screening preflight, 32x16 plane-strain BFS.
Stops if Case A changes sign or a new ratio contradicts the abstract range.
"""
import csv
from pathlib import Path
import tpfem as t
keys=('C11','C12','C13','C33','e31','e33','k33','a1','a3','p3')
path=Path('results_wp8/oat_sensitivity_preflight.csv')
with path.open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['nx','nz','parameter','factor','value','V_A','V_E','V_D','screening_ratio','abstract_range_conflict'])
 for key in keys:
  for factor in (.9,1.1):
   m=dict(t.MAT);m[key]*=factor
   a=t.solve_bfs(32,16,mat=m)['V'];e=t.solve_bfs(32,16,mat=m,pyro=False)['V']
   d=m['p3']*t.DT*t.H/(2*m['k33']);ratio=(a-e)/d
   conflict=ratio<.39915 or ratio>=.53735
   w.writerow([32,16,key,factor,m[key],a,e,d,ratio,conflict]);f.flush()
   print(key,factor,'A',a,'E',e,'ratio',ratio,'range-conflict',conflict,flush=True)
   if a>=0 or conflict:raise SystemExit('STOP: total-voltage sign or sampled screening range changed; no manuscript result added.')
