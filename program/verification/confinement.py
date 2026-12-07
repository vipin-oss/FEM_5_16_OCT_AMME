"""WP2: consistent transverse restraint and generalized plane strain.
No new material parameters; all tensors from the pinned 2D baseline.
The reduced restraint is a local energetic idealization, not a width model.
"""
import csv
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
import tpfem as t

def inputs(m, case, reduction):
    m=dict(m)
    if case=='E': m['p3']=0.
    C,e,k=t.blocks(m)
    c=np.array([m['C12'],m['C13'],0.])
    ey=np.array([0.,m['e31']])
    a_y=m['a1'] if reduction=='full' else 0.
    a=np.array([m['a1'],m['a3'],0.])
    b=C@a+c*a_y
    by=c@a+m['C11']*a_y
    p=np.array([0.,m['p3']])
    return m,C,e,k,c,ey,b,by,p

def condensed(m, case, reduction, lam):
    m,C,e,k,c,ey,b,by,p=inputs(m,case,reduction)
    # Additional local restraint energy (K/2)*eps_yy^2,
    # lam=K/(K+C_yyyy); inverse denominator=(1-lam)/C_yyyy.
    f=(1-lam)/m['C11']
    C=C-f*np.outer(c,c)
    e=e-f*np.outer(ey,c)
    k=k+f*np.outer(ey,ey)
    b=b-f*c*by
    p=p+f*ey*by
    return C,e,k,b,p

def reduced_material(m, case, reduction, lam):
    C,e,k,b,p=condensed(m,case,reduction,lam)
    # map arbitrary reduced load into an equivalent 2D reference encoding;
    # use bmode='simplified' to obtain C*a_eff exactly (not physical alpha).
    aa=np.linalg.solve(C,b)
    return dict(m,C11=C[0,0],C13=C[0,1],C33=C[1,1],C44=C[2,2],
                e31=e[1,0],e33=e[1,1],e15=e[0,2],k11=k[0,0],k33=k[1,1],
                a1=aa[0],a3=aa[1],p3=p[1])

def local_fe(nx,nz,case,reduction,lam):
    return t.solve_bfs(nx,nz,mat=reduced_material(t.MAT,case,reduction,lam),
                       bmode='simplified',clamp='classical')['V']

def interior(case,reduction,lam):
    C,e,k,b,p=condensed(t.MAT,case,reduction,lam)
    # stress-free axial/thickness, D_z=0; unknown E_z (not phi_z).
    M=np.block([[C[:2,:2],-e[1:2,:2].T],[e[1:2,:2],k[1:2,1:2]]])
    E=np.linalg.solve(M,np.r_[b[:2],-p[1]])[-1]
    return -E*t.DT*t.H/2

def gps(nx,nz,case,reduction,force_free=True):
    m,C,e,k,c,ey,b,by,p=inputs(t.MAT,case,reduction)
    # The constant eps_yy is a generalized global strain; the root clamp
    # restrains u,w only. It does not represent a fully clamped 3D root.
    r=t.solve_bfs(nx,nz,mat=m,bmode=reduction,clamp='classical')
    if not force_free: return r['V'],0.
    a,bh=t.L/nx,t.H/nz
    _,_,_,Fb,_,Fp,_=t.bfs_element(a,bh,m)
    g=np.zeros(len(r['q']))
    for ex in range(nx):
        for ez in range(nz):
            nodes=[(ex+i)*(nz+1)+ez+j for i,j in t.CORN]
            dm=np.array([9*n+k for n in nodes for k in range(4)]+[9*n+4+k for n in nodes for k in range(4)])
            pm=np.array([9*n+8 for n in nodes])
            g[dm]+=Fb@c
            g[pm]+=Fp@ey
    gr=np.asarray(r['T'].T@g).ravel()
    area=t.L*t.H
    K=sp.bmat([[r['Kr'],sp.csc_matrix(gr[:,None])],
                [sp.csc_matrix(gr[None,:]),sp.csc_matrix([[m['C11']*area]])]],format='csc')
    f=np.r_[r['fr'],by*area*t.DT/2]
    S=sp.diags(1/np.sqrt(abs(K.diagonal())))
    y=S@spsolve(S@K@S,S@f)
    q=r['T']@y[:-1]
    return q[9*nz+8],y[-1]

def main():
    rows=[]
    for n in (16,32,48):
        for lam in (0.,.25,.5,.75,1.):
            for case in ('A','E'):
                for red in ('full','simplified'):
                    v=local_fe(n,n//2,case,red,lam)
                    rows.append(('local',n,n//2,lam,case,red,v,interior(case,red,lam),None))
        for case in ('A','E'):
            for red in ('full','simplified'):
                v,ey=gps(n,n//2,case,red)
                rows.append(('GPS force-free',n,n//2,None,case,red,v,None,ey))
    for case in ('A','E'):
        for red in ('full','simplified'):
            m=dict(t.MAT)
            if case=='E': m['p3']=0.
            ref=t.solve_bfs(48,24,mat=m,bmode=red,clamp='classical')['V']
            v=local_fe(48,24,case,red,1.)
            assert np.isclose(v,ref,rtol=1e-9,atol=1e-12)
            print('plane-strain endpoint PASS',case,red,v)
            # long-beam plane stress FE compared to analytical limit
            old=t.L
            try:
                t.L=100e-6
                v=local_fe(400,16,case,red,0.)
            finally:
                t.L=old
            exact=interior(case,red,0.)
            print('long-span plane-stress comparison',case,red,v,exact)
            rows.append(('long-span plane stress',400,16,0.,case,red,v,exact,None))
    with open('confinement.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['regime','nx','nz','lambda','case','reduction','voltage_V','interior_V','global_eps_yy']);w.writerows(rows)
    for row in rows:
        if row[1]==48: print(row)

if __name__=='__main__': main()

