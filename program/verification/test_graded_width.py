"""Element patch and mesh checks for the graded Hex8 implementation."""
import numpy as np
import width3d as w
import width3d_graded_check as g

for width in (1,20,22,24,25,30,40,50,100):
    meshes=[g.lateral(width,k) for k in (1,2,3)]
    for y in meshes:
        assert np.all(np.diff(y)>0)
        np.testing.assert_allclose(y+y[::-1],width*1e-6,rtol=1e-12,atol=1e-18)
    for a,b in zip(meshes,meshes[1:]):
        for x in a: assert np.min(np.abs(b-x))<1e-17
print('PASS positive, symmetric, nested lateral meshes')
a,b,c=.5e-6,.8e-6,.3e-6
C,e,k,_,_=w.tensors('A','full');K,_,_=w.elem(a,b,c,'A','full')
U=np.array([[1e-4,2e-5,3e-5],[-4e-5,5e-5,6e-5],[7e-5,8e-5,-9e-5]])
grad=np.array([2e5,3e5,-4e5]);xyz=w.CORN*np.array([a,b,c]);q=np.r_[(xyz@U.T).ravel(),xyz@grad]
eps=np.array([U[0,0],U[1,1],U[2,2],U[1,2]+U[2,1],U[0,2]+U[2,0],U[0,1]+U[1,0]])
energy=(eps@C@eps+2*grad@e@eps-grad@k@grad)*a*b*c
np.testing.assert_allclose(q@K@q,energy,rtol=1e-12)
print('PASS affine 3D electroelastic element patch')
