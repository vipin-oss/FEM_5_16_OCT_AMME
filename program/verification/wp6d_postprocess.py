"""Postprocess independently solved WP6d data; plotted lines only guide the eye."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path('results_wp6d');rows=list(csv.DictReader((out/'basis_solves.csv').open()));assert len(rows)==81
G={}
for r in rows:G.setdefault((r['model'],r['e31_C_m2'],r['width_h'],r['level']),{})[r['load']]=r
coef=[]
for (model,e,w,level),group in G.items():
 assert set(group)=={'basis_a','basis_b','nominal'}
 a,b,v=(float(group[k]['V']) for k in ['basis_a','basis_b','nominal'])
 residual=v-(21.8*a-4.3*b);assert abs(residual)<1e-10 and abs(b)>1e-14
 coef.append(dict(model=model,e31_C_m2=e,width_h=w,level=level,a_V_per_microK=a,b_V_per_microK=b,zero_alpha3_over_alpha1=-a/b,zero_alpha3_micro_per_K=-21.8*a/b,nominal_direct_V=v,linearity_residual_V=residual))
def write(name,rs):
 with (out/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rs[0]),lineterminator='\n');w.writeheader();w.writerows(rs)
write('coefficients.csv',coef)
mesh=[]
for e in (-1.3,-.7,-.1):
 for width in (5,20,40,100):
  def get(l):return next(r for r in coef if r['model']=='3D' and float(r['e31_C_m2'])==e and int(r['width_h'])==width and int(r['level'])==l)
  x,y=get(1),get(2);delta=y['nominal_direct_V']-x['nominal_direct_V']
  mesh.append(dict(e31_C_m2=e,width_h=width,V_level1=x['nominal_direct_V'],V_level2=y['nominal_direct_V'],delta_V_level2_minus_level1=delta,a_level1=x['a_V_per_microK'],a_level2=y['a_V_per_microK'],delta_a=y['a_V_per_microK']-x['a_V_per_microK'],b_level1=x['b_V_per_microK'],b_level2=y['b_V_per_microK'],delta_b=y['b_V_per_microK']-x['b_V_per_microK'],ratio_level1=x['zero_alpha3_over_alpha1'],ratio_level2=y['zero_alpha3_over_alpha1'],delta_ratio=y['zero_alpha3_over_alpha1']-x['zero_alpha3_over_alpha1'],near_zero_mesh_sensitive=abs(y['nominal_direct_V'])<=5*abs(delta) or x['nominal_direct_V']*y['nominal_direct_V']<=0))
write('mesh_sensitivity.csv',mesh)
summary=[]
for e in (-1.3,-.7,-.1):
 rs=sorted([r for r in coef if r['model']=='3D' and float(r['e31_C_m2'])==e and int(r['level'])==2],key=lambda x:int(x['width_h']))
 brackets=[(x,y) for x,y in zip(rs,rs[1:]) if x['nominal_direct_V']*y['nominal_direct_V']<0]
 for x,y in brackets:
  root=int(x['width_h'])-x['nominal_direct_V']*(int(y['width_h'])-int(x['width_h']))/(y['nominal_direct_V']-x['nominal_direct_V'])
  summary.append(dict(e31_C_m2=e,bracket_low=x['width_h'],bracket_high=y['width_h'],interpolated_crossing_width_h=root,status='interpolated between sampled widths; not a certified crossing'))
 if not brackets:summary.append(dict(e31_C_m2=e,bracket_low='',bracket_high='',interpolated_crossing_width_h='',status='no sign-change bracket among sampled widths'))
write('brackets.csv',summary)
r=list(csv.DictReader(Path('program/verification/lattice_source.csv').open()))[:4]
t=np.array([float(d['T_K']) for d in r]);c=np.array([float(d['c_A']) for d in r]);x=t-t.mean();X=np.column_stack([np.ones(4),x]);beta=np.linalg.lstsq(X,c,rcond=None)[0];res=c-X@beta
se=np.sqrt(res@res/2/(x@x))/c.mean()*1e6;fit=beta[1]/c.mean()*1e6
fig,axes=plt.subplots(1,2,figsize=(11,4.5),layout='constrained')
for e in (-1.3,-.7,-.1):
 rs=sorted([r for r in coef if r['model']=='3D' and float(r['e31_C_m2'])==e and int(r['level'])==2],key=lambda x:int(x['width_h']))
 w=[int(r['width_h']) for r in rs]
 axes[0].plot(w,[r['nominal_direct_V'] for r in rs],marker='o',label=f'e31 = {e:g} C/m²')
 axes[1].plot(w,[r['zero_alpha3_micro_per_K'] for r in rs],marker='o',label=f'e31 = {e:g} C/m²')
axes[0].axhline(0,color='black',lw=.7);axes[0].set(xlabel='W/h',ylabel='Case E voltage (V)',title='Nominal thermal expansion')
axes[1].axhspan(fit-se,fit+se,color='green',alpha=.16,label='Four-point fit ± 1 SE');axes[1].axhspan(-4.3-se,-4.3+se,color='gold',alpha=.18,label='Nominal ± 1 fit SE');axes[1].axhline(-4.3,color='black',ls='--',lw=1,label='Nominal alpha3')
axes[1].set(xlabel='W/h',ylabel='Zero-line alpha3 (10⁻⁶/K)',title='alpha1 fixed at 21.8 × 10⁻⁶/K')
for ax in axes:ax.legend(fontsize=8);ax.set_xticks([5,20,40,100]);ax.grid(alpha=.2)
fig.savefig(out/'e31_polarity_map.png',dpi=180);fig.savefig(out/'e31_polarity_map.pdf');plt.close(fig)
print('Max absolute linearity residual V',max(abs(r['linearity_residual_V']) for r in coef));print('fit slope',fit,'fit SE',se)
for r in summary:print(r)
for r in mesh:print(r)
