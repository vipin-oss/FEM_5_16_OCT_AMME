"""Lv et al., Coatings 11 (2021) 687, Sec 4.2 Case 1, Table 2.
3D Hex8 benchmark, p=0; no imposed equipotential except bottom ground.
Interpret printed piezo units as C/m^2 per constitutive equation; T=200 K as increment.
Mesh distribution not specified, so independent structured meshes, not claimed exact mesh replication."""
import csv,numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
import width3d as w

def tensors(case,red):
    E,nu=96.2e9,.3
    mu=E/(2*(1+nu));l=E*nu/((1+nu)*(1-2*nu))
    C=np.zeros((6,6));C[:3,:3]=l;C[:3,:3]+=2*mu*np.eye(3);C[3:,3:]=mu*np.eye(3)
    e=np.zeros((3,6));e[0,4]=e[1,3]=-.39;e[2,:3]=[-.66,-.66,1.57]
    return C,e,np.eye(3)*8.092e-12,C@np.array([8.53e-6]*3+[0]*3),np.zeros(3)

def solve(nx,ny,nz):
    a,b,c=.005/nx,.1/ny,.01/nz
    old=w.tensors;w.tensors=tensors
    try:K0,f0,_=w.elem(a,b,c,'E','full')
    finally:w.tensors=old
    nn=(nx+1)*(ny+1)*(nz+1);nd=4*nn
    nid=lambda i,j,k:(i*(ny+1)+j)*(nz+1)+k
    ex,ey,ez=np.meshgrid(np.arange(nx),np.arange(ny),np.arange(nz),indexing='ij')
    lo=np.column_stack([ex.ravel(),ey.ravel(),ez.ravel()])
    nodes=nid(*(lo[:,None,:]+w.CORN[None,:,:]).transpose(2,0,1))
    dm=(4*nodes[:,:,None]+np.arange(3)).reshape(-1,24);dof=np.column_stack([dm,4*nodes+3])
    f=np.zeros(nd);np.add.at(f,dof.ravel(),np.tile(200*f0,len(dof)))
    rows=np.repeat(dof,32,axis=1).ravel();cols=np.tile(dof,(1,32)).ravel()
    K=sp.coo_matrix((np.tile(K0.ravel(),len(dof)),(rows,cols)),shape=(nd,nd)).tocsr()
    ix,iy,iz=np.meshgrid(np.arange(nx+1),np.arange(ny+1),np.arange(nz+1),indexing='ij')
    ids=nid(ix,iy,iz);ends=np.r_[ids[:,0,:].ravel(),ids[:,-1,:].ravel()]
    fixed=np.r_[(4*ends[:,None]+np.arange(3)).ravel(),(4*ids[:,:,0]+3).ravel()]
    free=np.setdiff1d(np.arange(nd),fixed);Kr=K[free][:,free].tocsc();fr=f[free]
    S=sp.diags(1/np.sqrt(abs(Kr.diagonal())));q=np.zeros(nd);q[free]=S@spsolve(S@Kr@S,S@fr)
    u=q[2::4];phi=q[3::4]
    residual=np.linalg.norm(S@(Kr@q[free]-fr))/np.linalg.norm(S@fr)
    return np.max(u),np.max(phi),residual,np.min(phi),np.min(u)

with open('thermal_benchmark_lv.csv','w',newline='') as f:
    wr=csv.writer(f);wr.writerow(['nx','ny','nz','max_uz_m','max_phi_V','scaled_residual','min_phi_V','min_uz_m','err_uz_vs_Abaqus','err_phi_vs_Abaqus'])
    for nx,ny,nz in [(3,50,6),(5,50,10),(6,100,12)]:
        u,p,r,pmin,umin=solve(nx,ny,nz)
        row=[nx,ny,nz,u,p,r,pmin,umin,abs(u-1.02e-5)/1.02e-5,abs(p-1.76e5)/1.76e5];wr.writerow(row);f.flush();print(row,flush=True)
