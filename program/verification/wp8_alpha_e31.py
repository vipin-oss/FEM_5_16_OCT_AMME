"""80x40 plane-strain phase diagram: basis solves plus archived nominal runs."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import tpfem as t
OUT=Path('results_wp8');N=(80,40);ALPHAS=np.arange(-16.,8.1,2.)

def solve(e31,a3,pyro):
 m=dict(t.MAT,e31=e31,a3=a3*1e-6)
 r=t.solve_bfs(*N,mat=m,pyro=pyro);v=r['V']
 if pyro and v>=0:raise RuntimeError('STOP: Case A changed sign')
 return v

def main():
 old=list(csv.DictReader(open('results_wp6d/coefficients.csv')))
 nom=list(csv.DictReader(open('results_wp8/restraint_e31_80x40.csv')))
 bases=[];rows=[];vd=t.MAT['p3']*t.DT*t.H/(2*t.MAT['k33'])
 for e31 in (-1.3,-1.,-.7,-.4,-.1):
  matches=[r for r in old if r['model']=='plane_strain' and abs(float(r['e31_C_m2'])-e31)<1e-9]
  if matches:
   r=matches[0]; a=float(r['a_V_per_microK'])*t.MAT['a1']*1e6;b=float(r['b_V_per_microK']);ve0=a
   n=next(x for x in nom if float(x['lambda'])==1 and abs(float(x['e31_C_m2'])-e31)<1e-9)
   va,ve=float(n['V_A_V']),float(n['V_E_V']);source='archived'
  else:
   ve0=solve(e31,0,False);ve1=solve(e31,1,False);b=ve1-ve0
   va=solve(e31,t.MAT['a3']*1e6,True);ve=ve0+b*t.MAT['a3']*1e6;source='new_80x40'
  offset=va-ve;root=-ve0/b
  bases.append((e31,ve0,b,offset,root,source))
  for alpha in ALPHAS:
   E=ve0+b*alpha;A=E+offset
   if A>=0: raise RuntimeError(f'STOP: Case A nonnegative e31={e31}, alpha3={alpha}: {A}')
   rows.append((80,40,e31,alpha,A,E,vd,(A-E)/vd))
  print('basis',bases[-1],flush=True)
 # Direct spot check confirms both p3 affine and alpha3 basis.
 directA=solve(-1.,4,True);directE=solve(-1.,4,False)
 rr=next(r for r in rows if r[2]==-1. and r[3]==4)
 if not np.allclose([directA,directE],rr[4:6],rtol=1e-8,atol=1e-10):raise RuntimeError('STOP: affine decomposition mismatch')
 with (OUT/'alpha_e31_basis.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['e31_C_m2','E_alpha3_zero_V','E_slope_V_per_microK','primary_driven_V','E_zero_alpha3_micro_per_K','source']);w.writerows(bases)
 with (OUT/'alpha_e31_phase.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['nx','nz','e31_C_m2','alpha3_micro_per_K','V_A_V','V_E_V','V_D_V','screening_ratio']);w.writerows(rows)
 # Plot re-read data, interpolating between five solved e31 lines for display only.
 d=np.genfromtxt(OUT/'alpha_e31_phase.csv',delimiter=',',names=True)
 xs=np.unique(d['e31_C_m2']);ys=np.unique(d['alpha3_micro_per_K']);z=np.array([d[d['e31_C_m2']==x]['V_E_V'] for x in xs]).T
 fig,ax=plt.subplots(figsize=(5.2,3.6),constrained_layout=True)
 cs=ax.contourf(xs,ys,z,levels=15,cmap='RdBu_r');fig.colorbar(cs,ax=ax,label='Case E voltage (V)')
 ax.contour(xs,ys,z,levels=[0],colors='black',linewidths=1.4);ax.set_xlabel('$e_{31}$ (C/m²)');ax.set_ylabel('$\\alpha_3$ ($10^{-6}$/K)');fig.savefig(OUT/'alpha_e31_phase.pdf')
 print('direct spot check',directA,directE,'Case A extrema',min(r[4] for r in rows),max(r[4] for r in rows),flush=True)
if __name__=='__main__':main()
