"""Archive and quantify 5% decay of Ez profile relative to x/h=8 reference."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import tpfem as t
OUT=Path('results_wp8')
def profile(nx,nz,clamp):
 r=t.solve_bfs(nx,nz,clamp=clamp)
 if r['V']>=0: raise RuntimeError('STOP: Case A changed sign')
 q=r['q'].reshape(nx+1,nz+1,9);phi=q[:,:,8]
 ez=-((phi[: -1,1:]-phi[: -1,:-1])+(phi[1:,1:]-phi[1:,:-1]))/(2*t.H/nz)
 return ez

def summarize(ez,nx,nz):
 # x=8h is a cell-center nearest to 8h (tie toward the clamp).
 x=(np.arange(nx)+.5)*t.L/nx/t.H; ref=int(np.argmin(abs(x-8.)))
 d=np.sqrt(np.mean((ez-ez[ref])**2,axis=1)); scale=d[0]
 if not scale>0: raise ValueError('undefined normalization')
 rel=d/scale
 # First center after the final excursion above threshold up to reference.
 exceed=np.flatnonzero(rel[:ref+1]>.05)
 idx=exceed[-1]+1 if len(exceed) else 0
 return x,rel,ref,idx

def main():
 fields=[]; summaries=[]
 for nx,nz in ((40,20),(80,40)):
  for clamp in ('classical','all'):
   ez=profile(nx,nz,clamp);x,d,ref,idx=summarize(ez,nx,nz)
   for i in range(nx):
    for j in range(nz): fields.append((nx,nz,clamp,i,j,x[i],(j+.5)/nz,ez[i,j]))
   summaries.append((nx,nz,clamp,x[ref],x[idx],d[idx],d[idx-1]))
   print(summaries[-1],flush=True)
 with (OUT/'root_layer_fields.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['nx','nz','clamp','ix','iz','x_over_h','z_over_h','Ez_V_per_m']);w.writerows(fields)
 with (OUT/'root_layer_width.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['nx','nz','clamp','reference_x_over_h','width_x_over_h','relative_at_width','relative_previous']);w.writerows(summaries)
 # Read the saved arrays before plotting.
 a=np.genfromtxt(OUT/'root_layer_fields.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
 fig,ax=plt.subplots(figsize=(5,3.4),constrained_layout=True)
 for nx,nz in ((40,20),(80,40)):
  for clamp in ('classical','all'):
   rows=a[(a['nx']==nx)&(a['clamp']==clamp)];ez=rows['Ez_V_per_m'].reshape(nx,nz)
   x,d,ref,idx=summarize(ez,nx,nz)
   ax.plot(x[:ref+1],d[:ref+1],label=f'{nx}×{nz}, {clamp}',linestyle='-' if clamp=='classical' else '--')
 ax.axhline(.05,color='black',linewidth=.7,linestyle=':');ax.set_xlabel('$x/h$');ax.set_ylabel('Relative profile difference');ax.set_yscale('log');ax.legend(frameon=False,fontsize=8);fig.savefig(OUT/'root_layer.pdf')
if __name__=='__main__':main()
