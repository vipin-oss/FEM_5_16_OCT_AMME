"""Check Hex8 element null modes, symmetry, and load/mapping identities."""
import numpy as np
import tpfem as t
import width3d as h
for case in ('A','D','E'):
 K,f0,fz=h.elem(.5e-6,.4e-6,.25e-6,case,'full')
 np.testing.assert_allclose(K,K.T,rtol=1e-13,atol=1e-22)
 # Relative residual in energy-scaled norm: element constant potential and translations.
 for j in range(4):
  q=np.zeros(32)
  if j<3:q[j:24:3]=1
  else:q[24:]=1
  res=K@q
  assert np.linalg.norm(res)<1e-12*np.linalg.norm(K)*np.linalg.norm(q)
  assert abs(q@f0)<1e-12*np.linalg.norm(f0)*np.linalg.norm(q)
  assert abs(q@fz)<1e-12*np.linalg.norm(fz)*np.linalg.norm(q)
for xyz in ((0,0,0),(.2,-.7,.9),(-1,1,-1)):
 N=np.prod((1+h.SIG*np.array(xyz))/2,axis=1)
 np.testing.assert_allclose(sum(N),1,atol=1e-15)
print('PASS Hex8 partition, tangent symmetry, rigid translation and potential gauge null modes')
