"""OLS window/curvature diagnostic from Nakatani lattice points, no FE rerun.

The linear slopes use slope/mean cell parameter. Quadratic slopes use
c'(300 K)/c_fit(300 K). Both are conditional regression diagnostics; neither
represents an independently established local derivative. V uses the rounded
48x24 plane-strain Case E coefficients from the existing paper.
"""
import argparse
import csv
from pathlib import Path
import numpy as np

p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);args=p.parse_args()
r=list(csv.DictReader((Path(__file__).parent/'lattice_source.csv').open()))
t=np.array([float(v['T_K']) for v in r]);a=np.array([float(v['a_A']) for v in r]);c=np.array([float(v['c_A']) for v in r])
rows=[]
for n in range(4,len(t)+1):
 x=t[:n];dx=x-x.mean()
 slope=lambda z: dx@(z[:n]-z[:n].mean())/(dx@dx)/z[:n].mean()*1e6
 a1,a3=slope(a),slope(c)
 p2=np.polyfit(x-300,c[:n],2)
 quadratic=p2[1]/p2[2]*1e6
 rows.append([int(x[0]),int(x[-1]),n,a1,a3,quadratic,.01529*a1+.03253*a3])
args.output.parent.mkdir(parents=True,exist_ok=True)
with args.output.open('w',newline='') as out:
 w=csv.writer(out);w.writerow(['Tmin_K','Tmax_K','n','alpha1_linear_micro_per_K','alpha3_linear_micro_per_K','alpha3_quadratic_derivative_300_micro_per_K','case_E_linear_plane_strain_V']);w.writerows(rows)
for row in rows: print(row)
