"""Plot the archived two-level 3D width screening comparison."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
r=np.genfromtxt('results_wp8/width_5_20.csv',delimiter=',',names=True)
fig,ax=plt.subplots(figsize=(4.8,3.2),constrained_layout=True)
for level in (1,2):
 d=r[r['level']==level];ax.plot(d['width_h'],d['screening_ratio'],marker='o',label=f'Level {level}')
ax.set_xticks([5,20]);ax.set_xlabel('$W/h$');ax.set_ylabel('Screening ratio');ax.legend(frameon=False);fig.savefig('results_wp8/width_5_20.pdf')
