"""Plot the CSV-backed equal temperature-difference profile study."""
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
rows=list(csv.DictReader(open('results_wp8/loading_profiles.csv',newline='')))
names=['linear','quadratic','uniform_plus_gradient']; labels=['Linear','Quadratic','Offset + gradient']
r=[next(x for x in rows if x['profile']==name and x['nx']=='32') for name in names]
x=np.arange(len(names));width=.24
fig,ax=plt.subplots(figsize=(6.4,3.2),layout='constrained')
for i,(key,label) in enumerate([('V_A','Case A'),('V_E','Case E diagnostic'),('V_D','Case D')]):
 ax.bar(x+(i-1)*width,[float(q[key]) for q in r],width=width,label=label)
ax.axhline(0,color='k',lw=.6);ax.set_xticks(x,labels);ax.set_ylabel('Open-circuit voltage (V)');ax.legend(frameon=False)
fig.savefig('results_wp8/loading_profiles.pdf')
