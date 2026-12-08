"""WP7 post-processing from archived solves (no new FE): 3D width decomposition, WP6c e31/e33 table, analytic screening formula, figure."""
import csv, glob, sys, numpy as np
sys.path.insert(0,'program/verification')
import tpfem as t
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':9,'axes.linewidth':0.6,'lines.linewidth':1.1,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
OI={'blue':'#0072B2','orange':'#E69F00','verm':'#D55E00','green':'#009E73','grey':'#555555'}
VD=t.MAT['p3']*(t.DT/2)*t.H/t.MAT['k33']
rd=lambda p:list(csv.DictReader(open(p)))
# 3D width
w3=[]
for f in glob.glob('results_width_refinement/width_*_level_2.csv'):
    r=rd(f); d={(x['case'],x['reduction']):float(x['V']) for x in r}; W=float(r[0]['width_h'])
    w3.append((W,d[('A','full')],d[('E','full')]))
w3.sort()
ps=rd('results_wp7/decomposition_nominal.csv')[0]
VA2,VE2=float(ps['V_A']),float(ps['V_E'])
with open('results_wp7/width3d_decomposition.csv','w',newline='') as f:
    c=csv.writer(f); c.writerow(['W_over_h','V_A','V_E_secondary','V_A_minus_V_E','screening_ratio','V_D'])
    for W,a,e in w3: c.writerow([W,a,e,a-e,(a-e)/VD,VD])
    c.writerow(['plane_strain',VA2,VE2,VA2-VE2,(VA2-VE2)/VD,VD])
# e31/e33 table
rows=rd('results_wp6c/piezo_sensitivity.csv'); d={}
for r in rows: d[(r['model'],float(r['e31_C_m2']),float(r['e33_C_m2']),r['case'])]=float(r['voltage_V'])
out=[]
def formula(e31,e33):
    m=dict(t.MAT,e31=e31,e33=e33); C,e,k=t.blocks(m)
    en=e[1:2,:2]; Cn=C[:2,:2]; kc=(en@np.linalg.solve(Cn,en.T)).item(); return k[1,1]/(k[1,1]+kc)
for model in ('plane_strain','3D_W_h_40'):
    for e31 in (-1.3,-0.7,-0.1):
        for e33 in (6.4,6.7,7.0):
            a=d[(model,e31,e33,'A')]; e=d[(model,e31,e33,'E')]
            out.append([model,e31,e33,a,e,a-e,(a-e)/VD,formula(e31,e33)])
with open('results_wp7/piezo_screening.csv','w',newline='') as f:
    c=csv.writer(f); c.writerow(['model','e31','e33','V_A','V_E','V_A_minus_V_E','screening_ratio','interior_formula_ratio']); c.writerows(out)
# figure
lam=rd('results_wp7/lambda_sweep.csv'); sp=rd('results_wp7/span_sweep.csv')
fig,ax=plt.subplots(1,3,figsize=(7.6,2.6),constrained_layout=True,gridspec_kw={'width_ratios':[1.35,1,1]})
lab=['$V_D$','primary\n(screened)','secondary\n($V_E$)','total\n($V_A$)']
vals=[VD,VA2-VE2,VE2,VA2]; cols=[OI['grey'],OI['blue'],OI['orange'],OI['verm']]
ax[0].bar(range(4),vals,color=cols); ax[0].axhline(0,color='k',lw=0.6); ax[0].set_xticks(range(4)); ax[0].set_xticklabels(lab,fontsize=6.5); ax[0].set_ylabel('voltage (V)')
for i,v in enumerate(vals): ax[0].annotate(f'{v:+.3f}',(i,v),ha='center',va='bottom' if v>0 else 'top',fontsize=7,xytext=(0,2 if v>0 else -2),textcoords='offset points')
ax[0].set_ylim(-4.2,0.9)
W=[x[0] for x in w3]; s3=[(x[1]-x[2])/VD for x in w3]
ax[1].plot(W,s3,'o-',color=OI['blue'],ms=3.5)
ax[1].axhline((VA2-VE2)/VD,color=OI['blue'],ls=':',lw=0.9); ax[1].annotate('plane strain',(98,(VA2-VE2)/VD),fontsize=7,va='bottom',ha='right',color=OI['blue'])
ax[1].set_xlabel('$W/h$'); ax[1].set_ylabel(r'screening ratio $(V_A-V_E)/V_D$'); ax[1].set_ylim(0.44,0.5)
ax[2].plot(W,[x[2] for x in w3],'s-',color=OI['orange'],ms=3.5,label='secondary $V_E$')
ax[2].plot(W,[x[1]-x[2] for x in w3],'o-',color=OI['blue'],ms=3.5,label='screened primary')
ax[2].plot(W,[x[1] for x in w3],'^-',color=OI['verm'],ms=3.5,label='total $V_A$')
ax[2].axhline(0,color='k',lw=0.6); ax[2].set_xlabel('$W/h$'); ax[2].set_ylabel('voltage (V)'); ax[2].legend(frameon=False,fontsize=7,loc='center right')
for a_,t_ in zip(ax,'abc'): a_.annotate(f'({t_})',(-0.02,1.03),xycoords='axes fraction',fontsize=9,fontweight='bold',ha='right')
fig.savefig('results_wp7/screening_decomposition.pdf'); fig.savefig('results_wp7/screening_decomposition.png',dpi=160)
print('3D', [(x[0],round((x[1]-x[2])/VD,4)) for x in w3])
for r in out: print(r[0],r[1],r[2],round(r[6],4),round(r[7],4))
