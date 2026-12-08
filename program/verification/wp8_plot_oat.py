"""Create sensitivity tornado plots from archived 80x40 outputs."""
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
rows=list(csv.DictReader(open('results_wp8/oat_sensitivity_80x40.csv',newline='')))
base=next(csv.DictReader(open('results_wp7/decomposition_nominal.csv',newline='')))
keys=sorted({r['parameter'] for r in rows},key=lambda k:max(abs(float(r['V_A'])-float(base['V_A'])) for r in rows if r['parameter']==k))
fig,axs=plt.subplots(1,3,figsize=(10,4.8),sharey=True,layout='constrained')
for ax,col,title in zip(axs,['V_A','V_E','screening_ratio'],['Change in Case A voltage (V)','Change in Case E voltage (V)','Change in screening ratio']):
 y=np.arange(len(keys));z=float(base[col])
 for j,factor in enumerate((.9,1.1)):
  vals=[float(next(r[col] for r in rows if r['parameter']==k and float(r['factor'])==factor))-z for k in keys]
  ax.barh(y+(j-.5)*.35,vals,height=.35,label='-10%' if factor==.9 else '+10%')
 ax.set_yticks(y,keys);ax.axvline(0,color='black',lw=.7);ax.set_xlabel(title);ax.grid(axis='x',alpha=.2)
axs[0].legend(frameon=False,loc='lower right');fig.savefig('results_wp8/oat_tornado.pdf')
