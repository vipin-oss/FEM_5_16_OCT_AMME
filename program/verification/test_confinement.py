import numpy as np
import confinement as c
import width3d as w
import tpfem as t
def check(name,actual,expected,rtol=1e-10,atol=1e-12):
    np.testing.assert_allclose(actual,expected,rtol=rtol,atol=atol)
    print('PASS',name)
# Independent reconstruction: 3D constitutive residual after elimination
m=t.MAT
for la in (0.,.25,.5,.75):
    K=m['C11']*la/(1-la)
    for case in ('A','E'):
        for red in ('full','simplified'):
            C3,e3,k3,b3,p3=w.tensors(case,red)
            eps=np.array([1e-4,0.,-2e-5,0.,3e-5,0.])
            E=np.array([2e5,0.,-3e5]);theta=7.
            eps[1]=(b3[1]*theta+e3[:,1]@E-C3[1,:]@eps)/(C3[1,1]+K)
            sig=C3@eps-e3.T@E-b3*theta
            D=e3@eps+k3@E+p3*theta
            C,e,k,b,p=c.condensed(m,case,red,la)
            i=[0,2,4];j=[0,2]
            check('stress condensation',C@eps[i]-e.T@E[j]-b*theta,sig[i])
            check('electric condensation',e@eps[i]+k@E[j]+p*theta,D[j])
            check('transverse spring equilibrium',sig[1]+K*eps[1],0.,atol=1e-7)
# Hex8 element patch: affine displacement and potential reproduce enthalpy.
a,b,d=.5e-6,.8e-6,.3e-6
C,e,k,bet,p=w.tensors('A','full')
K,_,_=w.elem(a,b,d,'A','full')
U=np.array([[1e-4,2e-5,3e-5],[-4e-5,5e-5,6e-5],[7e-5,8e-5,-9e-5]])
g=np.array([2e5,3e5,-4e5])
xyz=w.CORN*np.array([a,b,d])
q=np.r_[(xyz@U.T).ravel(),xyz@g]
eps=np.array([U[0,0],U[1,1],U[2,2],U[1,2]+U[2,1],U[0,2]+U[2,0],U[0,1]+U[1,0]])
v=(eps@C@eps+2*g@e@eps-g@k@g)*a*b*d
check('hex8 affine electroelastic energy',q@K@q/v,1.)
check('hex8 relative symmetry',np.linalg.norm(K-K.T)/np.linalg.norm(K),0.)

