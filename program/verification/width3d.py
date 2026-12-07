"""Finite-width 3D independent trilinear hex solver.
C66=134 GPa: Zgonik et al. PRB 50 (1994) 5941, Table I row 15,
doi:10.1103/PhysRevB.50.5941. Other coefficients use baseline dataset.
All lateral faces traction-free and electrically insulating; root fixed,
bottom grounded; top one floating equipotential with zero net charge.
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
import csv
import tpfem as t

def tensors(case, reduction):
    m=t.MAT
    C=np.zeros((6,6))
    C[:3,:3]=[[m['C11'],m['C12'],m['C13']],[m['C12'],m['C11'],m['C13']],[m['C13'],m['C13'],m['C33']]]
    C[3:,3:]=np.diag([m['C44'],m['C44'],134e9])
    e=np.zeros((3,6))
    e[0,4]=e[1,3]=m['e15'];e[2,:3]=[m['e31'],m['e31'],m['e33']]
    k=np.diag([m['k11'],m['k11'],m['k33']])
    alpha=np.array([m['a1'],m['a1'] if reduction=='full' else 0.,m['a3'],0.,0.,0.])
    p=np.array([0.,0.,m['p3'] if case=='A' else 0.])
    return C,e,k,C@alpha,p

CORN=np.array([(i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)])
SIG=2*CORN-1

def elem(a,b,c,case,red):
    C,e,k,bet,p=tensors(case,red)
    K=np.zeros((32,32)); f0=np.zeros(32); fz=np.zeros(32)
    for xi in (-1/np.sqrt(3),1/np.sqrt(3)):
        for eta in (-1/np.sqrt(3),1/np.sqrt(3)):
            for zeta in (-1/np.sqrt(3),1/np.sqrt(3)):
                q=np.array([xi,eta,zeta])
                fac=(1+SIG*q)/2
                d=np.array([SIG[:,j]*np.prod(fac[:,[i for i in range(3) if i!=j]],axis=1)/[a,b,c][j] for j in range(3)])
                X,Y,Z=d
                B=np.zeros((6,24))
                B[0,0::3]=X;B[1,1::3]=Y;B[2,2::3]=Z
                B[3,1::3]=Z;B[3,2::3]=Y
                B[4,0::3]=Z;B[4,2::3]=X
                B[5,0::3]=Y;B[5,1::3]=X
                w=a*b*c/8
                K[:24,:24]+=w*B.T@C@B;K[:24,24:]+=w*B.T@e.T@d
                K[24:,:24]+=w*d.T@e@B;K[24:,24:]-=w*d.T@k@d
                fe=w*np.r_[B.T@bet,-d.T@p]
                f0+=fe;fz+=fe*(1+zeta)*c/2
    return K,f0,fz

def solve(nx,ny,nz,width,case,red):
    W=width*t.H
    a,b,c=t.L/nx,W/ny,t.H/nz
    K0,f0,fz=elem(a,b,c,case,red)
    nn=(nx+1)*(ny+1)*(nz+1);nd=4*nn
    nid=lambda i,j,k:(i*(ny+1)+j)*(nz+1)+k
    ex,ey,ez=np.meshgrid(np.arange(nx),np.arange(ny),np.arange(nz),indexing='ij')
    lo=np.column_stack([ex.ravel(),ey.ravel(),ez.ravel()])
    nodes=nid(*(lo[:,None,:]+CORN[None,:,:]).transpose(2,0,1))
    dm=(4*nodes[:,:,None]+np.arange(3)).reshape(-1,24)
    dof=np.column_stack([dm,4*nodes+3])
    f=np.zeros(nd)
    el_f=(t.DT/t.H)*(f0[None,:]*lo[:,2,None]*c+fz[None,:])
    np.add.at(f,dof.ravel(),el_f.ravel())
    rows=np.repeat(dof,32,axis=1).ravel();cols=np.tile(dof,(1,32)).ravel()
    K=sp.coo_matrix((np.tile(K0.ravel(),len(dof)),(rows,cols)),shape=(nd,nd)).tocsr()
    ix,iy,iz=np.meshgrid(np.arange(nx+1),np.arange(ny+1),np.arange(nz+1),indexing='ij')
    ids=nid(ix,iy,iz)
    fixed=np.r_[(4*ids[0].ravel()[:,None]+np.arange(3)).ravel(),(4*ids[:,:,0]+3).ravel()]
    top=(4*ids[:,:,-1]+3).ravel();master=top[0]
    free=np.setdiff1d(np.arange(nd),np.r_[fixed,top[1:]])
    pos=np.full(nd,-1);pos[free]=np.arange(len(free))
    T=sp.csr_matrix((np.ones(len(free)+len(top)-1),(np.r_[free,top[1:]],np.r_[np.arange(len(free)),np.full(len(top)-1,pos[master])])),shape=(nd,len(free)))
    Kr=(T.T@K@T).tocsc();fr=T.T@f
    S=sp.diags(1/np.sqrt(abs(Kr.diagonal())))
    q=S@spsolve(S@Kr@S,S@fr)
    residual=np.linalg.norm(S@(Kr@q-fr))/max(np.linalg.norm(S@fr),1e-30)
    return q[pos[master]],len(free),residual

def main():
    with open('width_3d.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['width_h','nx','ny','nz','case','reduction','V','ndof','scaled_relative_residual'])
        for width in (1,5,20):
            for r in (1,2):
                nx,ny,nz=20*r,width*r,2*r
                for case in ('A','E'):
                    for red in ('full','simplified'):
                        v,nd,res=solve(nx,ny,nz,width,case,red)
                        row=[width,nx,ny,nz,case,red,v,nd,res]
                        w.writerow(row);f.flush();print(row,flush=True)
if __name__=='__main__':main()

