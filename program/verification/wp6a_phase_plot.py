"""Postprocess solved phase basis; interpolation is explicitly visual only."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path('results_wp6a');data=list(csv.DictReader((out/'phase_solves.csv').open()))
expected=6*2*3+2*3
assert len(data)==expected, f'incomplete: {len(data)} of {expected}'
keys=['model','width_h','level']
groups={}
for r in data:groups.setdefault(tuple(r[k] for k in keys),{})[r['case']]=r
outrows=[]
for (model,width,level),v in groups.items():
 assert set(v)=={'basis_a','basis_b','nominal'}
 a,b,n=(float(v[key]['V']) for key in ('basis_a','basis_b','nominal'))
 residual=n-(21.8*a-4.3*b)
 assert abs(residual)<1e-10
 outrows.append([model,width,level,a,b,-a/b,n,residual])
with (out/'phase_coefficients.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['model','width_h','level','a_V_per_microK','b_V_per_microK','zero_alpha3_over_alpha1','nominal_direct_V','nominal_linearity_residual_V']);w.writerows(outrows)
# Quantify both boundary-ratio and nominal-voltage mesh sensitivity.
with (out/'mesh_sensitivity.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['width_h','V_level1','V_level2','delta_V_level2_minus_level1','ratio_level1','ratio_level2','delta_ratio_level2_minus_level1','a_level1','a_level2','b_level1','b_level2'])
 for width in (1,5,20,40,50,100):
  coarse=next(row for row in outrows if row[0]=='3D' and int(row[1])==width and int(row[2])==1)
  fine=next(row for row in outrows if row[0]=='3D' and int(row[1])==width and int(row[2])==2)
  w.writerow([width,coarse[6],fine[6],fine[6]-coarse[6],coarse[5],fine[5],fine[5]-coarse[5],coarse[3],fine[3],coarse[4],fine[4]])
# Fit SE independently from the same four-point OLS definition.
r=list(csv.DictReader((Path('program/verification/lattice_source.csv')).open()))[:4]
t=np.array([float(d['T_K']) for d in r]);c=np.array([float(d['c_A']) for d in r]);x=t-t.mean();X=np.column_stack([np.ones(4),x]);beta=np.linalg.lstsq(X,c,rcond=None)[0];res=c-X@beta
se=np.sqrt(res@res/2/(x@x))/c.mean()*1e6; fit=beta[1]/c.mean()*1e6
fine=sorted((r for r in outrows if r[0]=='3D' and int(r[2])==2), key=lambda r:float(r[1])); xs=np.array([float(r[1]) for r in fine]);aa=np.array([r[3] for r in fine]);bb=np.array([r[4] for r in fine]);gridx=np.linspace(xs[0],xs[-1],400);gridy=np.linspace(-25,12,300);a=np.interp(gridx,xs,aa);b=np.interp(gridx,xs,bb);V=21.8*a[None,:]+gridy[:,None]*b[None,:]
fig,ax=plt.subplots(figsize=(8,5.3),layout='constrained');cf=ax.contourf(gridx,gridy,V,levels=21,cmap='RdBu_r');fig.colorbar(cf,ax=ax,label='Case E voltage (V)');ax.contour(gridx,gridy,V,levels=[0],colors='black',linewidths=1.5)
ax.plot(xs,-21.8*aa/bb,'ko',ms=3,label='Basis-predicted zero at sampled width')
ax.axhspan(-4.3-se,-4.3+se,facecolor='none',edgecolor='gold',hatch='///',linewidth=0,label='Nominal alpha3 ± 1 SE*')
ax.axhspan(fit-se,fit+se,color='lime',alpha=.16,label='Four-point slope ± 1 SE*');ax.axhline(-4.3,color='gold',lw=1.5,label='Nominal alpha3')
ax.set(xlabel='W/h (sampled 3D geometries)',ylabel='alpha3 (10^-6 / K)',title='Case E phase map, alpha1 fixed at 21.8 × 10^-6 / K');ax.legend(loc='lower right',fontsize=7);ax.text(.01,.01,'Between sampled widths: visual linear interpolation only. *SE is four-point OLS.',transform=ax.transAxes,fontsize=7,va='bottom',bbox=dict(facecolor='white',alpha=.75,edgecolor='none'));fig.savefig(out/'phase_case_E.png',dpi=170);fig.savefig(out/'phase_case_E.pdf');plt.close(fig)
print('fit alpha3',fit,'SE',se,'max linearity residual',max(abs(x[7]) for x in outrows))
for row in outrows:print(row)
