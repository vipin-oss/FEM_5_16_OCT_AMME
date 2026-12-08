"""Algebra checks for WP8a transcription against independent implemented blocks."""
import numpy as np
import tpfem as t
import confinement as c
import width3d as w
m=t.MAT
C,e,k,b,p=w.tensors('A','full')
np.testing.assert_allclose(b[:3],[(m['C11']+m['C12'])*m['a1']+m['C13']*m['a3']]*2+[2*m['C13']*m['a1']+m['C33']*m['a3']])
np.testing.assert_array_equal(e[0],[0,0,0,0,m['e15'],0])
np.testing.assert_array_equal(e[1],[0,0,0,m['e15'],0,0])
np.testing.assert_array_equal(e[2],[m['e31'],m['e31'],m['e33'],0,0,0])
for lam in np.linspace(0,1,6):
 for case in ('A','E'):
  cc,ee,kk,bb,pp=c.condensed(m,case,'full',lam)
  nn=cc[:2,:2]; en=ee[1,:2]; beta=bb[:2]
  denom=kk[1,1]+en@np.linalg.solve(nn,en)
  voltage=t.H*t.DT/2*(pp[1]+en@np.linalg.solve(nn,beta))/denom
  np.testing.assert_allclose(voltage,c.interior(case,'full',lam),rtol=1e-12,atol=1e-14)
# Hermite endpoint values and physical derivatives follow the documented order.
np.testing.assert_allclose(t.herm(0,0.73)[0],[1,0,0,0])
np.testing.assert_allclose(t.herm(1,0.73)[0],[0,0,1,0])
np.testing.assert_allclose(t.herm(0,0.73)[1],[0,1,0,0])
np.testing.assert_allclose(t.herm(1,0.73)[1],[0,0,0,1])
print('PASS full 4mm contraction and piezoelectric matrices, Hermite endpoints, condensed interior voltage for A and E')
