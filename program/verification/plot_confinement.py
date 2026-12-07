import numpy as np, csv
from scipy.optimize import brentq
import confinement as c
import tpfem as t
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
r=brentq(lambda lam:c.local_fe(48,24,'E','full',lam),.25,.5,xtol=1e-9)
ri=brentq(lambda lam:c.interior('E','full',lam),.25,.5)
print('FE restraint zero crossing',r,'residual V',c.local_fe(48,24,'E','full',r))
print('analytic interior restraint zero crossing',ri,'residual V',c.interior('E','full',ri))
with open('zero_crossings.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['model','lambda','residual_V']);w.writerow(['48x24 BFS',r,c.local_fe(48,24,'E','full',r)]);w.writerow(['analytic interior',ri,c.interior('E','full',ri)])
a=list(csv.DictReader(open('confinement.csv'))); b=list(csv.DictReader(open('width_3d.csv')))
fig,axs=plt.subplots(2,2,figsize=(7.4,5.8),layout='constrained')
for j,case in enumerate(('A','E')):
    for red,sty in [('full','o-'),('simplified','s--')]:
        z=[x for x in a if x['regime']=='local' and x['nx']=='48' and x['case']==case and x['reduction']==red]
        axs[0,j].plot([float(x['lambda']) for x in z],[float(x['voltage_V']) for x in z],sty,label=red)
        z=[x for x in b if x['nx']=='40' and x['case']==case and x['reduction']==red]
        axs[1,j].plot([float(x['width_h']) for x in z],[float(x['V']) for x in z],sty,label=red)
        z=[x for x in b if x['nx']=='20' and x['case']==case and x['reduction']==red]
        axs[1,j].plot([float(x['width_h']) for x in z],[float(x['V']) for x in z],'.',color='0.4',label='coarse mesh' if red=='full' else None)
    axs[0,j].set(xlabel='Local restraint parameter',ylabel='Voltage (V)',title='Case '+case+' - reduced 2D')
    axs[1,j].set(xlabel='Width/thickness',ylabel='Voltage (V)',title='Case '+case+' - free-edge 3D')
    for ax in axs[:,j]:
        ax.axhline(0,color='0.65',lw=.7);ax.legend(fontsize=8);ax.grid(alpha=.2)
axs[0,1].axvline(r,color='0.4',ls=':',lw=1)
fig.savefig('Fig10_confinement.pdf')

