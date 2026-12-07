import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
a=list(csv.DictReader(open('confinement.csv')))
b=list(csv.DictReader(open('width_3d.csv')))
c=list(csv.DictReader(open('width_3d_extended.csv')))
fig,axs=plt.subplots(2,2,figsize=(8,6),layout='constrained')
for j,case in enumerate(('A','E')):
    for red,marker,col in [('full','o','#0072B2'),('simplified','s','#D55E00')]:
        label='Full' if red=='full' else 'Omitted y'
        z=[r for r in a if r['regime']=='local' and r['nx']=='48' and r['case']==case and r['reduction']==red]
        axs[0,j].plot([float(r['lambda']) for r in z],[float(r['voltage_V']) for r in z],marker+'-',c=col,label=label)
        axs[0,j].plot([float(r['lambda']) for r in z],[float(r['interior_V']) for r in z],':',c=col,label=label+' interior')
        for nx in ('20','40'):
            z=[r for r in b+c if r['nx']==nx and r['case']==case and r['reduction']==red]
            axs[1,j].plot([float(r['width_h']) for r in z],[float(r['V']) for r in z],marker,ls='none',c=col,mfc=col if nx=='40' else 'none',label=label+(' fine' if nx=='40' else ' coarse'))
    axs[0,j].set(xlabel='Local restraint parameter',ylabel='Voltage (V)',title='Case '+case+' | reduced 2D')
    axs[1,j].set(xlabel='Width/thickness (sampled only)',ylabel='Voltage (V)',title='Case '+case+' | free-side 3D')
    for ax in axs[:,j]:ax.axhline(0,color='.5',lw=.7);ax.legend(fontsize=7);ax.grid(alpha=.2)
axs[0,1].axvline(.47895364386107747,color='0.4',lw=.8,ls='--')
fig.savefig('Fig10_extended_confinement.pdf')
