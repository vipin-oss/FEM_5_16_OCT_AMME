"""Published constrained thickness-stretch verification (not thermal/device validation).
Pouladkhan, Journal of American Science 17(4), 2021, 1-8, DOI 10.7537/marsjas170421.01.
Tables 1,2,6; Eqs 24-35. Exact uniform-strain field; pressure 1 Pa; thickness 1 mm.
The FE restriction enforces u_x=0 and x-independent w,phi; reference is Table 6 analytical values,
not the separately clamped 3D Abaqus boundary layer model in Table 7.
"""
import csv
import numpy as np
import tpfem as t
# Table 1 stiffness units 1e10 Pa, Table 2 dielectric units 1e-8 F/m.
data={
 'PZT-4':([13.9,7.78,7.40,11.5,2.56],[-5.2,15.1,12.7,.646,.562],[6.44e-12,.387,-.0173]),
 'PZT-7A':([14.8,7.61,8.13,13.1,2.53],[-2.1,9.5,9.2,.407,.208],[5.74e-12,.412,-.0262])}
def solve(m,n):
    a=.1;h=.001/n
    Kuu,Kup,Kpp,*_=t.bfs_element(a,h,m)
    K0=np.block([[Kuu,Kup],[Kup.T,-Kpp]])
    nd=3*(n+1);K=np.zeros((nd,nd));f=np.zeros(nd)
    for j in range(n):
        T=np.zeros((36,nd))
        for i,(_,iz) in enumerate(t.CORN):
            node=j+iz;T[16+4*i,3*node]=1;T[16+4*i+2,3*node+1]=1;T[32+i,3*node+2]=1
        K+=T.T@K0@T
    f[3*n]=a*1.0
    free=np.setdiff1d(np.arange(nd),[0,2])
    Kr=K[np.ix_(free,free)];S=1/np.sqrt(abs(Kr.diagonal()))
    q=np.zeros(nd);q[free]=S*np.linalg.solve(S[:,None]*Kr*S[None,:],S*f[free])
    eps=q[3*n]/.001;E=-q[3*n+2]/.001
    return np.array([eps,m['C13']*eps-m['e31']*E,E])
with open('published_benchmark.csv','w',newline='') as f:
    wr=csv.writer(f);wr.writerow(['material','nz','quantity','FE','published_rounded','relative_error'])
    for mat,(c,e,ref) in data.items():
        m=dict(zip(['C11','C12','C13','C33','C44'],np.array(c)*1e10))
        m.update(dict(zip(['e31','e33','e15','k11','k33'],e)));m['k11']*=1e-8;m['k33']*=1e-8
        for n in (1,4,8):
            ans=solve(m,n)
            for q,v,r in zip(('eps33','sig11','E3'),ans,ref):
                row=[mat,n,q,v,r,abs((v-r)/r)];wr.writerow(row);print(row)

