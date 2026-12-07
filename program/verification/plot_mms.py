import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
a=list(csv.DictReader(open('mms.csv')))
fig,axs=plt.subplots(2,2,figsize=(7.2,5.4),layout='constrained')
for ax,key,title in zip(axs.ravel(),['u_L2','u_H1seminorm','phi_L2','phi_H1seminorm'],['Displacement L2','Displacement H1 seminorm','Potential L2','Potential H1 seminorm']):
    for p,style in [('1','o-'),('2','s--')]:
        x=[r for r in a if r['potential_order']==p]
        ax.loglog([1/int(r['n']) for r in x],[float(r[key]) for r in x],style,label='BFS+Q'+p)
    ax.set(xlabel='Element size',ylabel='Error norm',title=title)
    ax.grid(which='both',alpha=.2);ax.legend()
fig.savefig('Fig11_mms.pdf')

