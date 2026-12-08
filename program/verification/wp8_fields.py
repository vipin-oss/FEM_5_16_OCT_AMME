"""Archive Case A BFS field maps and plot solely from the archived values."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import tpfem as t
OUT=Path('results_wp8');OUT.mkdir(exist_ok=True)
nx,nz=80,40
r=t.solve_bfs(nx,nz,clamp='classical');Q=r['q'].reshape((nx+1)*(nz+1),9)
fld=lambda col: np.array([[Q[ix*(nz+1)+iz,col] for ix in range(nx+1)] for iz in range(nz+1)])
phi,exx,u,w=(fld(i) for i in (8,1,0,4))
Ez=-(phi[1:,:]-phi[:-1,:])/(t.H/nz);Ezc=(Ez[:,1:]+Ez[:,:-1])/2
X=np.linspace(0,t.L,nx+1);Z=np.linspace(0,t.H,nz+1)
with (OUT/'field_nodes.csv').open('w',newline='') as f:
 c=csv.writer(f,lineterminator="\n");c.writerow(['ix','iz','x_m','z_m','phi_V','eps_xx','u_m','w_m'])
 for iz in range(nz+1):
  for ix in range(nx+1):c.writerow([ix,iz,X[ix],Z[iz],phi[iz,ix],exx[iz,ix],u[iz,ix],w[iz,ix]])
with (OUT/'field_cells.csv').open('w',newline='') as f:
 c=csv.writer(f,lineterminator="\n");c.writerow(['ix','iz','x_center_m','z_center_m','Ez_V_per_m'])
 for iz in range(nz):
  for ix in range(nx):c.writerow([ix,iz,(X[ix]+X[ix+1])/2,(Z[iz]+Z[iz+1])/2,Ezc[iz,ix]])
# Re-read the CSVs: plot coordinates and colours depend only on archived data.
n=np.genfromtxt(OUT/'field_nodes.csv',delimiter=',',names=True);c=np.genfromtxt(OUT/'field_cells.csv',delimiter=',',names=True)
shape=(nz+1,nx+1);cs=(nz,nx)
X=n['x_m'].reshape(shape)[0]*1e6;Z=n['z_m'].reshape(shape)[:,0]*1e6
Xm=c['x_center_m'].reshape(cs)[0]*1e6;Zm=c['z_center_m'].reshape(cs)[:,0]*1e6
phi=n['phi_V'].reshape(shape);exx=n['eps_xx'].reshape(shape);mag=np.hypot(n['u_m'],n['w_m']).reshape(shape)*1e9;Ezc=c['Ez_V_per_m'].reshape(cs)
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':9,'axes.linewidth':0.6,'lines.linewidth':1.1,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(2,2,figsize=(6.8,4.8),constrained_layout=True)
def pm(a,x,z,F,cmap,lab,tag,**kw):
 im=a.pcolormesh(x,z,F,cmap=cmap,shading='auto',rasterized=True,**kw);a.set_xlabel(r'$x$ ($\mu$m)');a.set_ylabel(r'$z$ ($\mu$m)');a.set_aspect('auto');cb=fig.colorbar(im,ax=a,pad=.01,shrink=.9);cb.set_label(lab);a.annotate(tag,(-.02,1.03),xycoords='axes fraction',fontsize=9,fontweight='bold',ha='right')
pm(ax[0,0],X,Z,phi,'viridis',r'$\phi$ (V)','(a)');pm(ax[0,1],Xm,Zm,Ezc/1e6,'viridis',r'$E_z$ ($10^{6}$ V m$^{-1}$)','(b)')
pm(ax[1,0],X,Z,exx*1e4,'RdBu_r',r'$\varepsilon_{xx}$ ($10^{-4}$)','(c)',vmin=-3.3,vmax=3.3);pm(ax[1,1],X,Z,mag,'viridis',r'$|\mathbf{u}|$ (nm)','(d)')
fig.savefig(OUT/'field_maps.pdf',dpi=300)
print('V_A',r['V'],'node rows',len(n),'cell rows',len(c),'top potential min/max',phi[-1].min(),phi[-1].max())
assert r['V']<0
