"""Numerical algebra tests for the expanded WP8 constitutive formulation."""
import numpy as np
import tpfem as t
import confinement as c
import width3d as w
m=t.MAT;C,e,k,b,p=w.tensors('A','full');C2,e2,k2=t.blocks(m)
np.testing.assert_allclose(C2,C[np.ix_([0,2,4],[0,2,4])])
np.testing.assert_allclose(e2,e[np.ix_([0,2],[0,2,4])])
np.testing.assert_allclose(k2,k[np.ix_([0,2],[0,2])])
np.testing.assert_allclose(t.beta(m,'full'),b[[0,2,4]])
strain=np.array([2e-5,-3e-5,1e-5]);E=np.array([2e3,-3e3]);theta=4.2
for case in ('A','E'):
 mm,cs,es,ks,cv,g,bs,by,ps=c.inputs(m,case,'full')
 for lam in (0.,.2,.5,.8,1.):
  f=(1-lam)/m['C11'];q=f*(by*theta+g@E-cv@strain)
  sig=cs@strain+cv*q-es.T@E-bs*theta
  D=es@strain+g*q+ks@E+ps*theta
  Cstar,estar,kstar,bstar,pstar=c.condensed(m,case,'full',lam)
  np.testing.assert_allclose(sig,Cstar@strain-estar.T@E-bstar*theta,rtol=2e-13,atol=1e-5)
  np.testing.assert_allclose(D,estar@strain+kstar@E+pstar*theta,rtol=2e-13,atol=1e-14)
for x,z in ((-.8,.3),(0.,0.),(.9,-.7)):
 N,Nx,Nz=t.q9_shape(x,z)
 np.testing.assert_allclose([sum(N),sum(Nx),sum(Nz)],[1.,0.,0.],atol=1e-14)
# Nodal interpolation and physical derivative of Hermite functions.
for x,n,d in ((0,[1,0,0,0],[0,1,0,0]),(1,[0,0,1,0],[0,0,0,1])):
 N,Nx=t.herm(x,.73);np.testing.assert_allclose(N,n);np.testing.assert_allclose(Nx,d)
print('PASS plane-block extraction, coupled Schur complements, Q9 partition and Hermite nodal properties')
