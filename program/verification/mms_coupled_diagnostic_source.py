"""WP3: manufactured coupled thermo-electroelastic BVP, BFS+Q1/Q2.
Dimensionless stress-charge scaling of baseline tensors, not a new material.
Exact functions vanish at boundary; compatible tangential Hermite traces fixed.
Smooth nonzero thermal load; body force and electric source from exact divergence.
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
import csv
import tpfem as t
C,e,k=t.blocks(t.MAT)
C=C/1e11;e=e/10;k=k/1e-9
beta=t.beta(t.MAT,'full')/1e6
p=np.array([0.,t.MAT['p3']/1e-4])
# These are dimensionless test coefficients, not a dimensional physical model.
pi=np.pi
def exact(x,z):
    def wave(a,b):
        X=a*pi;Z=b*pi
        s=np.sin(X*x)*np.sin(Z*z)
        return s,np.array([X*np.cos(X*x)*np.sin(Z*z),Z*np.sin(X*x)*np.cos(Z*z)]),np.array([[-X*X*s,X*Z*np.cos(X*x)*np.cos(Z*z)],[X*Z*np.cos(X*x)*np.cos(Z*z),-Z*Z*s]])
    u,du,hu=wave(1,1);v,dv,hv=wave(2,1);ph,dp,hp=wave(1,2)
    theta=np.cos(pi*x)*np.sin(pi*z)
    dth=np.array([-pi*np.sin(pi*x)*np.sin(pi*z),pi*np.cos(pi*x)*np.cos(pi*z)])
    dep=np.array([hu[0],hv[1],hu[1]+hv[0]])
    ds=C@dep+e.T@hp-beta[:,None]*dth
    dD=e@dep-k@hp+p[:,None]*dth
    src=np.array([-ds[0,0]-ds[2,1],-ds[2,0]-ds[1,1],-dD[0,0]-dD[1,1]])
    return np.array([u,v,ph]),np.array([du,dv,dp]),theta,src
def shape(s,z,h,order):
    Nx,dNx=t.herm(s,h);Nz,dNz=t.herm(z,h)
    N=np.empty(16);dx=np.empty(16);dz=np.empty(16)
    for c,(ix,iz) in enumerate(t.CORN):
        for j,(tx,tz) in enumerate(((0,0),(1,0),(0,1),(1,1))):
            i,k0=2*ix+tx,2*iz+tz
            N[4*c+j]=Nx[i]*Nz[k0];dx[4*c+j]=dNx[i]*Nz[k0];dz[4*c+j]=Nx[i]*dNz[k0]
    B=np.zeros((3,32));B[0,:16]=dx;B[1,16:]=dz;B[2,:16]=dz;B[2,16:]=dx
    if order==1:
        l=lambda x:(np.array([1-x,x]),np.array([-1,1])/h)
    else:
        l=lambda x:(np.array([2*(x-.5)*(x-1),4*x*(1-x),2*x*(x-.5)]),np.array([4*x-3,4-8*x,4*x-1])/h)
    a,da=l(s);b,db=l(z)
    pN=np.outer(a,b).ravel();P=np.array([np.outer(da,b).ravel(),np.outer(a,db).ravel()])
    return N,np.array([dx,dz]),B,pN,P
def solve(n,order):
    h=1/n;nm=(n+1)**2;npn=(order*n+1)**2
    nd=8*nm+npn;f=np.zeros(nd);rows=[];cols=[];vals=[]
    mid=lambda i,j:i*(n+1)+j
    eid=lambda i,j:8*nm+i*(order*n+1)+j
    qg,wg=np.polynomial.legendre.leggauss(6);qg=(qg+1)/2;wg=wg/2
    quad=[(s,z,wx*wz*h*h,*shape(s,z,h,order)) for s,wx in zip(qg,wg) for z,wz in zip(qg,wg)]
    nn=32+(order+1)**2
    K=np.zeros((nn,nn))
    for s,z,w,N,d,B,pN,P in quad:
        K[:32,:32]+=w*B.T@C@B;K[:32,32:]+=w*B.T@e.T@P
        K[32:,:32]+=w*P.T@e@B;K[32:,32:]-=w*P.T@k@P
    maps=[]
    for ix in range(n):
        for iz in range(n):
            nodes=[mid(ix+i,iz+j) for i,j in t.CORN]
            dm=np.array([8*a+j for a in nodes for j in range(4)]+[8*a+4+j for a in nodes for j in range(4)])
            pm=np.array([eid(order*ix+i,order*iz+j) for i in range(order+1) for j in range(order+1)])
            dofs=np.r_[dm,pm];maps.append((ix,iz,dofs))
            fe=np.zeros(nn)
            for s,z,w,N,d,B,pN,P in quad:
                _,_,th,src=exact((ix+s)*h,(iz+z)*h)
                fe[:32]+=w*(B.T@beta*th+np.r_[N*src[0],N*src[1]])
                fe[32:]+=w*(-P.T@p*th+pN*src[2])
            f[dofs]+=fe
            rr,cc=np.meshgrid(dofs,dofs,indexing='ij');rows.append(rr.ravel());cols.append(cc.ravel());vals.append(K.ravel())
    K=sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(nd,nd))
    fixed=set()
    for ix in range(n+1):
        for iz in range(n+1):
            if ix in (0,n):
                for j in (0,2,4,6):fixed.add(8*mid(ix,iz)+j)
            if iz in (0,n):
                for j in (0,1,4,5):fixed.add(8*mid(ix,iz)+j)
    for ix in range(order*n+1):
        for iz in range(order*n+1):
            if ix in (0,order*n) or iz in (0,order*n):fixed.add(eid(ix,iz))
    free=np.setdiff1d(np.arange(nd),list(fixed))
    Kr=K[free][:,free].tocsc();S=sp.diags(1/np.sqrt(abs(Kr.diagonal())))
    q=np.zeros(nd);q[free]=S@spsolve(S@Kr@S,S@f[free])
    err=np.zeros(6)
    for ix,iz,dofs in maps:
        uc,vc,pc=q[dofs[:16]],q[dofs[16:32]],q[dofs[32:]]
        for s,z,w,N,d,B,pN,P in quad:
            ex,grad,_,_=exact((ix+s)*h,(iz+z)*h)
            dh=np.array([d@uc,d@vc,P@pc])-grad
            ev=np.array([N@uc,N@vc,pN@pc])-ex
            eps=np.array([dh[0,0],dh[1,1],dh[0,1]+dh[1,0]])
            err+=w*np.array([ev[:2]@ev[:2],np.sum(dh[:2]**2),ev[2]**2,dh[2]@dh[2],eps@C@eps,dh[2]@k@dh[2]])
    return np.sqrt(err),len(free)
if __name__=='__main__':
    names=['u_L2','u_H1seminorm','phi_L2','phi_H1seminorm','mechanical_energy','electric_energy']
    with open('mms.csv','w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['potential_order','n','ndof']+names+['rate_'+x for x in names])
        for order in (1,2):
            prev=None
            for n in (4,8,16,32):
                err,nd=solve(n,order);rate=np.log2(prev/err) if prev is not None else [None]*6
                row=[order,n,nd,*err,*rate];wr.writerow(row);f.flush();print(row,flush=True);prev=err

