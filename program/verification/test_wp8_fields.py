"""Recompute and verify every archived nodal and cell field value."""
from pathlib import Path
import numpy as np
import tpfem as t
nodes=np.genfromtxt('results_wp8/field_nodes.csv',delimiter=',',names=True)
cells=np.genfromtxt('results_wp8/field_cells.csv',delimiter=',',names=True)
nx,nz=80,40
assert len(nodes)==(nx+1)*(nz+1) and len(cells)==nx*nz
sol=t.solve_bfs(nx,nz,clamp='classical');q=sol['q'].reshape((nx+1)*(nz+1),9)
# Report mismatches separately by quantity: their physical units differ.
for field,col in [('phi_V',8),('eps_xx',1),('u_m',0),('w_m',4)]:
 expected=np.array([q[int(row['ix'])*(nz+1)+int(row['iz']),col] for row in nodes])
 difference=np.abs(nodes[field]-expected)
 print(f'{field}: max absolute mismatch {difference.max():.17g}',flush=True)
 np.testing.assert_allclose(nodes[field],expected,rtol=1e-6,atol=1e-12)
for row in nodes:
 ix,iz=int(row['ix']),int(row['iz'])
 np.testing.assert_allclose([row['x_m'],row['z_m']],[ix*t.L/nx,iz*t.H/nz],rtol=1e-12,atol=1e-18)
expected_cells=[]
for row in cells:
 ix,iz=int(row['ix']),int(row['iz'])
 phi=lambda x,z:q[x*(nz+1)+z,8]
 expected_cells.append(-((phi(ix,iz+1)-phi(ix,iz))+(phi(ix+1,iz+1)-phi(ix+1,iz)))/(2*t.H/nz))
print(f"Ez_V_per_m: max absolute mismatch {np.max(np.abs(cells['Ez_V_per_m']-expected_cells)):.17g}",flush=True)
np.testing.assert_allclose(cells['Ez_V_per_m'],expected_cells,rtol=1e-6,atol=1e-8)
assert sol['V']<0
assert abs(sol['V']-(-1.4979788139245769))<1e-9
s=Path('wp6b_body.tex').read_text()
assert 'results_wp8/field_maps.pdf' in s and '$-1.5$~V' in s and '$-7.1$~nm' in s
assert abs(float(q[nx*(nz+1)+nz//2,4])*1e9+7.1)<0.1
print('PASS all archived Case A nodal fields, cell-averaged Ez, voltage and manuscript statements')
