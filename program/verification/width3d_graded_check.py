"""Nested lateral-edge graded Hex8 meshes; same constitutive law and BC as width3d."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu, minres
import csv
import width3d as w
import tpfem as t

def lateral(width, level):
    """Symmetric edge refinement, nested dy subdivision; length unit is h."""
    if width <= 0 or level not in (1, 2, 3):
        raise ValueError('width must be positive and level must be 1, 2 or 3')
    edge=np.array([0., .25, .5, 1., 2., 4., 8., 12.])
    if width <= 24:
        edge=edge[edge < width/2]
        y=np.unique(np.r_[edge, width/2, width-edge])
    else:
        middle=np.linspace(12., width-12., int(np.ceil((width-24.)/4.))+1)
        y=np.unique(np.r_[edge, middle, width-edge])
    # Edge widths grow geometrically; subdivide all intervals for nested levels.
    for _ in range(level-1):
        y=np.sort(np.r_[y,(y[1:]+y[:-1])/2])
    assert np.all(np.diff(y)>0) and np.isclose(y[-1],width)
    return y*t.H

def solve(width,level,half=False,lateral_level=None,nx_override=None,nz_override=None,solver="direct",maxiter=2000,rtol=1e-8):
    lateral_level = level if lateral_level is None else lateral_level
    y=lateral(width,lateral_level)
    if half:
        mid = np.flatnonzero(np.isclose(y / t.H, width / 2, rtol=0, atol=1e-10))
        if len(mid) != 1: raise ValueError('half-width mesh lacks a center node')
        y = y[:mid[0]+1]
    nx,nz=nx_override or 20*level,nz_override or 2*level;ny=len(y)-1
    a,c=t.L/nx,t.H/nz
    nn=(nx+1)*(ny+1)*(nz+1);nd=4*nn
    nid=lambda i,j,k:(i*(ny+1)+j)*(nz+1)+k
    ex,ey,ez=np.meshgrid(np.arange(nx),np.arange(ny),np.arange(nz),indexing='ij')
    lo=np.column_stack([ex.ravel(),ey.ravel(),ez.ravel()])
    nodes=nid(*(lo[:,None,:]+w.CORN[None,:,:]).transpose(2,0,1))
    dm=(4*nodes[:,:,None]+np.arange(3)).reshape(-1,24);dof=np.column_stack([dm,4*nodes+3])
    K=sp.csr_matrix((nd,nd));F=np.zeros((nd,4))
    combos=[('E','full')] if solver == 'minres' else [('A','full'),('A','simplified'),('E','full'),('E','simplified')]
    F=np.zeros((nd,len(combos)))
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
    if half: fixed=np.r_[fixed,(4*ids[:,-1,:]+1).ravel()]  # u_y=0 on symmetry plane
    top=(4*ids[:,:,-1]+3).ravel();master=top[0]
    free=np.setdiff1d(np.arange(nd),np.r_[fixed,top[1:]])
    pos=np.full(nd,-1);pos[free]=np.arange(len(free))
    T=sp.csr_matrix((np.ones(len(free)+len(top)-1),(np.r_[free,top[1:]],np.r_[np.arange(len(free)),np.full(len(top)-1,pos[master])])),shape=(nd,len(free)))
    Kr=(T.T@K@T).tocsc();fr=T.T@F
    s=1/np.sqrt(abs(Kr.diagonal()));S=sp.diags(s);scaled=(S@Kr@S).tocsr()
    if solver == 'direct':
        lu=splu(scaled.tocsc()); q=s[:,None]*lu.solve(s[:,None]*fr)
    else:
        rhs=s*fr[:,0]; iterations=[0]
        def callback(x):
            iterations[0]+=1
            if iterations[0] % 100 == 0:
                print('MINRES iterations',iterations[0], 'true_relative_residual',np.linalg.norm(scaled@x-rhs)/np.linalg.norm(rhs),flush=True)
        print('MINRES start',width,'dofs',len(free),'nnz',scaled.nnz,flush=True)
        x,info=minres(scaled,rhs,rtol=rtol,maxiter=maxiter,callback=callback,check=True)
        actual=np.linalg.norm(scaled@x-rhs)/np.linalg.norm(rhs)
        print('MINRES end info',info,'iterations',iterations[0],'true_relative_residual',actual,flush=True)
        if info != 0 or actual > 1e-7: raise RuntimeError('MINRES did not achieve required true relative residual')
        q=(s*x)[:,None]
    rows=[]
    for ic,(case,red) in enumerate(combos):
        res=np.linalg.norm(s*(Kr@q[:,ic]-fr[:,ic]))/np.linalg.norm(s*fr[:,ic])
        rows.append([width,level,nx,ny,nz,min(np.diff(y))/t.H,max(np.diff(y))/t.H,case,red,q[pos[master],ic],len(free),res])
    return rows

if __name__=='__main__':
    import argparse, pathlib
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--width',type=float,required=True)
    parser.add_argument('--level',type=int,choices=(1,2,3),required=True)
    parser.add_argument('--output',type=pathlib.Path,required=True)
    parser.add_argument('--solver',choices=('direct','minres'),default='direct',help='MINRES solves Case E full only with diagonal scaling')
    parser.add_argument('--maxiter',type=int,default=2000)
    parser.add_argument('--rtol',type=float,default=1e-8)
    parser.add_argument('--half',action='store_true',help='use symmetry about mid-width')
    parser.add_argument('--lateral-level',type=int,choices=(1,2,3),help='override lateral refinement level; report explicitly')
    parser.add_argument('--nx',type=int,help='override longitudinal element count')
    parser.add_argument('--nz',type=int,help='override thickness element count')
    args=parser.parse_args()
    rows=solve(args.width,args.level,half=args.half,lateral_level=args.lateral_level,nx_override=args.nx,nz_override=args.nz,solver=args.solver,maxiter=args.maxiter,rtol=args.rtol)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['width_h','level','nx','ny','nz','min_dy_h','max_dy_h','case','reduction','V','ndof','scaled_relative_residual','lateral_level','half_symmetry']);wr.writerows([row + [args.lateral_level or args.level, args.half] for row in rows])
    for row in rows:print(row,flush=True)
