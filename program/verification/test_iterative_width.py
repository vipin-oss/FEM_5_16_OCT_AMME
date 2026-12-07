"""Compare diagonal MINRES with direct solution on a small graded mesh."""
import numpy as np
import width3d_graded_check as g
r=g.solve(30,1,solver='direct')
direct=next(x[9] for x in r if x[7:9]==['E','full'])
iterative=g.solve(30,1,solver='minres',maxiter=15000,rtol=1e-14)[0]
np.testing.assert_allclose(iterative[9],direct,rtol=1e-8,atol=1e-11)
assert iterative[11]<1e-7
print('PASS MINRES vs direct Case E voltage',direct,iterative[9])
