"""WP6c: nine independently assembled material points, both cases and models."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import tpfem as t
import confinement as c
import width3d_graded_check as g
out=Path('results_wp6c');out.mkdir(exist_ok=True)
original=t.MAT.copy(); rows=[]
fields=['model','e31_C_m2','e33_C_m2','case','voltage_V','nx','ny','nz','scaled_relative_residual']
try:
 for e31 in (-1.3,-0.7,-0.1):
  for e33 in (6.4,6.7,7.0):
   t.MAT.update(e31=e31,e33=e33)
   for case in ('E','A'):
    mat=c.reduced_material(t.MAT,case,'full',1.)
    r=t.solve_bfs(80,40,mat=mat,bmode='simplified',clamp='classical')
    rows.append(['plane_strain',e31,e33,case,r['V'],80,'',40,''])
   for r in g.solve(40,2,half=True):
    if r[8]=='full':
     assert r[11]<1e-8
     rows.append(['3D_W_h_40',e31,e33,r[7],r[9],r[2],r[3],r[4],r[11]])
   with (out/'piezo_sensitivity.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(fields);w.writerows(rows)
   print('completed',e31,e33,rows[-4:],flush=True)
finally:
 t.MAT.clear();t.MAT.update(original)
fig,axes=plt.subplots(1,2,figsize=(10,4),constrained_layout=True)
for ax,model in zip(axes,['plane_strain','3D_W_h_40']):
 for case in ('E','A'):
  for e33 in (6.4,6.7,7.0):
   group=[r for r in rows if r[0]==model and r[3]==case and r[2]==e33]
   ax.plot([r[1] for r in group],[r[4] for r in group],marker='o',linestyle='-' if case=='E' else '--',label=f'{case}, e33={e33}')
 ax.axhline(0,color='black',lw=.6);ax.set(title=model.replace('_',' '),xlabel=r'$e_{31}$ (C/m²)',ylabel='Voltage (V)');ax.legend(fontsize=7,ncol=2)
fig.savefig(out/'piezo_sensitivity.png',dpi=180);fig.savefig(out/'piezo_sensitivity.pdf');plt.close(fig)
m=original;a1=m['a1'];a3=m['a3'];d31=-33.4e-12;d33=90e-12
ce31=d31*(m['C11']+m['C12'])+d33*m['C13'];ce33=2*d31*m['C13']+d33*m['C33']
with (out/'free_body_diagnostic.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['form','e31_effective_C_m2','e33_effective_C_m2','alpha1_micro_per_K','alpha3_micro_per_K','p1_microC_m2_K','p2_microC_m2_K','total_microC_m2_K','alpha3_for_p2_plus72_micro_per_K'])
 for form,e31,e33 in [('e_table_II',m['e31'],m['e33']),('d_table_III_times_c_table_II',ce31,ce33)]:
  p2=(2*e31*a1+e33*a3)*1e6
  w.writerow([form,e31,e33,a1*1e6,a3*1e6,-341,p2,-341+p2,(72-2*e31*a1*1e6)/e33])
