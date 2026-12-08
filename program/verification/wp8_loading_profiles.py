"""Independent quadrature of temperature-load profiles for BFS plane strain."""
import csv
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
import tpfem as t

def fe_load(nx,nz,m,shape):
 a,b=t.L/nx,t.H/nz;nn=(nx+1)*(nz+1);f=np.zeros(nn*9)
 xg,wg=t.gauss(4);bet=t.beta(m,'full');pv=np.array([0.,m['p3']])
 for ex in range(nx):
  for ez in range(nz):
   nodes=[(ex+i)*(nz+1)+ez+j for i,j in t.CORN]
   dm=np.array([9*n+k for n in nodes for k in range(4)]+[9*n+4+k for n in nodes for k in range(4)])
   pm=np.array([9*n+8 for n in nodes]);fu=np.zeros(32);fp=np.zeros(4)
   for xi,wx in zip(xg,wg):
    for et,wz in zip(xg,wg):
     sx,sz=(xi+1)/2,(et+1)/2;nxv,dx=t.herm(sx,a);nzv,dz=t.herm(sz,b)
     Nx=[];Nz=[]
     for ix,iz in t.CORN:
      for tx,tz in ((0,0),(1,0),(0,1),(1,1)):
       i=2*ix+tx;j=2*iz+tz;Nx.append(dx[i]*nzv[j]);Nz.append(nxv[i]*dz[j])
     Nx=np.array(Nx);Nz=np.array(Nz)
     B=np.zeros((3,32));B[0,:16]=Nx;B[1,16:]=Nz;B[2,:16]=Nz;B[2,16:]=Nx
     lx=[1-sx,sx];lz=[1-sz,sz];G=np.array([[(-1 if ix==0 else 1)/a*lz[iz] for ix,iz in t.CORN],[lx[ix]*(-1 if iz==0 else 1)/b for ix,iz in t.CORN]])
     zz=(ez+sz)/nz;theta=t.DT*shape(zz);weight=wx*wz*a*b/4
     fu+=weight*(B.T@bet)*theta;fp-=weight*(G.T@pv)*theta
   f[dm]+=fu;f[pm]+=fp
 return f

def main():
 profiles={'linear':lambda z:z,'quadratic':lambda z:z*z,'uniform_aux':lambda z:1.,'uniform_plus_gradient':lambda z:.5+z}
 rows=[]
 for nx,nz in ((16,8),(32,16)):
  answers={}
  for case in ('A','E','D'):
   kw={'A':{},'E':{'pyro':False},'D':{'piezo':False}}[case]
   base=t.solve_bfs(nx,nz,**kw);m=dict(t.MAT)
   if case=='E':m['p3']=0.
   if case=='D':m['e15']=m['e31']=m['e33']=0.
   Kr=base['Kr'];T=base['T'];S=sp.diags(1/np.sqrt(abs(Kr.diagonal())));K=(S@Kr@S).tocsc()
   for name,shape in profiles.items():
    load=fe_load(nx,nz,m,shape);fr=T.T@load;q=T@(S@spsolve(K,S@fr));voltage=float(q[9*nz+8]);answers[(case,name)]=voltage
    if name=='linear':
     for inds in (np.array([i for i in range(len(load)) if i%9!=8]),np.arange(8,len(load),9)):
      assert np.linalg.norm(load[inds]-base['f'][inds]) <= 1e-12*np.linalg.norm(base['f'][inds])+1e-28
     np.testing.assert_allclose(voltage,base['V'],rtol=1e-9,atol=1e-12)
  for name in profiles:
   a,e,d=(answers[(c,name)] for c in ('A','E','D'));ratio=(a-e)/d
   rows.append([nx,nz,name,a,e,d,ratio]);print(nx,nz,name,a,e,d,ratio,flush=True)
   if a>=0:raise RuntimeError('STOP: total Case A non-negative')
  for case in ('A','E','D'):
   np.testing.assert_allclose(answers[(case,'uniform_plus_gradient')],answers[(case,'linear')]+.5*answers[(case,'uniform_aux')],rtol=1e-10,atol=1e-12)
 path=Path('results_wp8/loading_profiles.csv')
 with path.open('w',newline='') as f:
  wr=csv.writer(f,lineterminator='\n');wr.writerow(['nx','nz','profile','V_A','V_E','V_D','screening_ratio']);wr.writerows(rows)
 print('PASS load affine identity and linear-profile baseline')
if __name__=='__main__':main()
