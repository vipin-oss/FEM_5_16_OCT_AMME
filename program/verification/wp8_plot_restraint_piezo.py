"""Plot archived joint sweeps; each cell is one solved parameter point."""
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
for name,column,label in [('e31','e31_C_m2',r'$e_{31}$ (C m$^{-2}$)'),('e33','e33_C_m2',r'$e_{33}$ (C m$^{-2}$)')]:
 rows=list(csv.DictReader(open(f'results_wp8/restraint_{name}_80x40.csv',newline='')))
 xs=sorted({float(r['lambda']) for r in rows});ys=sorted({float(r[column]) for r in rows})
 fig,axs=plt.subplots(1,2,figsize=(7.0,3.2),layout='constrained')
 for ax,key,title in zip(axs,['V_A_V','screening_ratio'],['Total Case A voltage (V)','Screening ratio']):
  values=np.array([[float(next(r[key] for r in rows if float(r['lambda'])==x and float(r[column])==y)) for x in xs] for y in ys])
  plot=ax.pcolormesh(xs,ys,values,shading='nearest',cmap='viridis')
  ax.set(xlabel=r'local restraint $\lambda$',ylabel=label,title=title,xticks=xs,yticks=ys)
  fig.colorbar(plot,ax=ax)
 fig.savefig(f'results_wp8/restraint_{name}_maps.pdf')
 print(name,'rows',len(rows),'ratio',min(float(r['screening_ratio']) for r in rows),max(float(r['screening_ratio']) for r in rows))
