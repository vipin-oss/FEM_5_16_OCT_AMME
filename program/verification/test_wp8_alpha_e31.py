"""Check archived affine phase points and independently solve off-basis points."""
import csv
import numpy as np
import tpfem as t
from wp8_alpha_e31 import solve
basis=list(csv.DictReader(open('results_wp8/alpha_e31_basis.csv')))
rows=list(csv.DictReader(open('results_wp8/alpha_e31_phase.csv')))
assert len(basis)==5 and len(rows)==65
for b in basis:
 e=float(b['e31_C_m2']); intercept=float(b['E_alpha3_zero_V']); slope=float(b['E_slope_V_per_microK']); offset=float(b['primary_driven_V'])
 np.testing.assert_allclose(intercept+slope*float(b['E_zero_alpha3_micro_per_K']),0,atol=1e-12)
 sub=[r for r in rows if float(r['e31_C_m2'])==e];assert len(sub)==13
 for r in sub:
  E=float(r['V_E_V']);A=float(r['V_A_V']);D=float(r['V_D_V'])
  np.testing.assert_allclose(E,intercept+slope*float(r['alpha3_micro_per_K']),atol=1e-12)
  np.testing.assert_allclose(A-E,offset,atol=1e-12)
  np.testing.assert_allclose((A-E)/D,float(r['screening_ratio']),rtol=1e-12)
  assert A<0
for e,alpha in ((-1.,4.),(-.4,-12.)):
 r=next(r for r in rows if float(r['e31_C_m2'])==e and float(r['alpha3_micro_per_K'])==alpha)
 for case,pyro in [('V_A_V',True),('V_E_V',False)]:
  np.testing.assert_allclose(solve(e,alpha,pyro),float(r[case]),rtol=1e-8,atol=1e-10)
body=open('wp6b_body.tex').read()
for b in basis:assert f"{float(b['E_zero_alpha3_micro_per_K']):.3f}" in body
print('PASS phase grid, affine decomposition, direct off-basis solves, Case A signs and table')
