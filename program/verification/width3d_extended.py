"""Nested lateral-edge graded Hex8 meshes; same constitutive law and BC as width3d."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
import csv
import width3d as w
import tpfem as t

def lateral(width, level):
    edge=np.array([0,.25,.5,1,2,4,8.])
    middle=np.linspace(8,width-8,int(np.ceil((width-16)/5))+1)
    y=np.unique(np.r_[edge,middle,width-edge])
    if level==2:y=np.sort(np.r_[y,(y[1:]+y[:-1])/2])
    return y*t.H

def solve(width,level):
    y=lateral(width,level);nx,nz=20*level,2*level;ny=len(y)-1
    a,c=t.L/nx,t.H/nz
    nn=(nx+1)*(ny+1)*(nz+1);nd=4*nn
    nid=lambda i,j,k:(i*(ny+1)+j)*(nz+1)+k
    ex,ey,ez=np.meshgrid(np.arange(nx),np.arange(ny),np.arange(nz),indexing='ij')
    lo=np.column_stack([ex.ravel(),ey.ravel(),ez.ravel()])
    nodes=nid(*(lo[:,None,:]+w.CORN[None,:,:]).transpose(2,0,1))
    dm=(4*nodes[:,:,None]+np.arange(3)).reshape(-1,24);dof=np.column_stack([dm,4*nodes+3])
    K=sp.csr_matrix((nd,nd));F=np.zeros((nd,4))
    combos=[('A','full'),('A','simplified'),('E','full'),('E','simplified')]
    # Cache by layer thickness, allowing roundoff in symmetric reflected coordinates.
    groups={}
    for j,b in enumerate(np.diff(y)):groups.setdefault(round(b/t.H,12),[]).append(j)
    for bh,js in groups.items():
        select=np.isin(lo[:,1],js);d=dof[select]
        k=None
        for ic,(case,red) in enumerate(combos):
            k0,f0,fz=w.elem(a,bh*t.H,c,case,red)
            if k is None:k=k0
            else:assert np.array_equal(k,k0)
            fe=(t.DT/t.H)*(f0[None,:]*lo[select,2,None]*c+fz[None,:])
            np.add.at(F[:,ic],d.ravel(),fe.ravel())
        rows=np.repeat(d,32,axis=1).ravel();cols=np.tile(d,(1,32)).ravel()
        K+=sp.coo_matrix((np.tile(k.ravel(),len(d)),(rows,cols)),shape=(nd,nd)).tocsr()
    ix,iy,iz=np.meshgrid(np.arange(nx+1),np.arange(ny+1),np.arange(nz+1),indexing='ij')
    ids=nid(ix,iy,iz);fixed=np.r_[(4*ids[0].ravel()[:,None]+np.arange(3)).ravel(),(4*ids[:,:,0]+3).ravel()]
    top=(4*ids[:,:,-1]+3).ravel();master=top[0]
    free=np.setdiff1d(np.arange(nd),np.r_[fixed,top[1:]])
    pos=np.full(nd,-1);pos[free]=np.arange(len(free))
    T=sp.csr_matrix((np.ones(len(free)+len(top)-1),(np.r_[free,top[1:]],np.r_[np.arange(len(free)),np.full(len(top)-1,pos[master])])),shape=(nd,len(free)))
    Kr=(T.T@K@T).tocsc();fr=T.T@F
    s=1/np.sqrt(abs(Kr.diagonal()));S=sp.diags(s);lu=splu((S@Kr@S).tocsc())
    q=s[:,None]*lu.solve(s[:,None]*fr)
    rows=[]
    for ic,(case,red) in enumerate(combos):
        res=np.linalg.norm(s*(Kr@q[:,ic]-fr[:,ic]))/np.linalg.norm(s*fr[:,ic])
        rows.append([width,level,nx,ny,nz,min(np.diff(y))/t.H,max(np.diff(y))/t.H,case,red,q[pos[master],ic],len(free),res])
    return rows

if __name__=='__main__':
    with open('width_3d_extended.csv','w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['width_h','level','nx','ny','nz','min_dy_h','max_dy_h','case','reduction','V','ndof','scaled_relative_residual'])
        for width in (50,100):
            for level in (1,2):
                for row in solve(width,level):wr.writerow(row);print(row,flush=True)
                f.flush()
