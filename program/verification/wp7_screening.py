"""WP7: decomposition of the total voltage into a piezoelectrically screened primary pyroelectric part and
the p3=0 (secondary, thermal-expansion) part. V is affine in p3 for fixed K, so V_A = V_E + (V_A - V_E) exactly.
Runs from repo root: python3 program/verification/wp7_screening.py   (writes results_wp7/)."""
import csv, os, sys, numpy as np
sys.path.insert(0, 'program/verification')
import tpfem as t, confinement as cf
os.makedirs('results_wp7', exist_ok=True)
m = t.MAT; DT = t.DT; H0 = t.H; L0 = t.L
VD = m['p3']*(DT/2)*H0/m['k33']                      # closed-form Case D
def w(name, rows, hdr):
    with open(f'results_wp7/{name}', 'w', newline='') as f:
        c = csv.writer(f); c.writerow(hdr); c.writerows(rows)
# analytic interior pieces, plane strain (lambda = 1): E_z/theta = -(p + e C^-1 beta)/(k + e C^-1 e^T)
def interior_parts(mat):
    C, e, k = t.blocks(mat)
    b = t.beta(mat, 'full')
    Cnn = C[:2, :2]; en = e[1:2, :2]; bn = b[:2]
    kc = (en @ np.linalg.solve(Cnn, en.T)).item()
    ps = (en @ np.linalg.solve(Cnn, bn)).item()
    k33 = k[1, 1]
    return k33, kc, ps
k33, kc, ps = interior_parts(m)
s_formula = k33/(k33+kc)
rows = []
# 1. nominal plane-strain decomposition
VA = t.solve_bfs(80, 40)['V']; VE = t.solve_bfs(80, 40, pyro=False)['V']
prim = VA - VE
rows.append(['plane_strain_80x40', VD, VA, VE, prim, prim/VD, VE/VA])
w('decomposition_nominal.csv', rows, ['model', 'V_D', 'V_A', 'V_E', 'V_A_minus_V_E', 'screening_ratio', 'V_E_over_V_A'])
VAint = cf.interior('A', 'full', 1.0); VEint = cf.interior('E', 'full', 1.0)
w('interior_formula_check.csv', [[k33, kc, ps, s_formula, VD*s_formula, VEint, VAint, VAint-VEint, (VAint-VEint)/VD]],
  ['kappa33', 'kappa_c_eCinv_eT', 'p_s_eCinv_beta', 'screening_formula', 'V_D_times_formula', 'V_E_interior', 'V_A_interior', 'V_A_minus_V_E_interior', 'ratio_interior'])
# 2. local restraint sweep (lambda): case A and E via condensed model
lam_rows = []
for lam in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
    a = cf.local_fe(80, 40, 'A', 'full', lam); e = cf.local_fe(80, 40, 'E', 'full', lam)
    lam_rows.append([lam, a, e, a-e, (a-e)/VD])
w('lambda_sweep.csv', lam_rows, ['lambda', 'V_A', 'V_E', 'V_A_minus_V_E', 'screening_ratio'])
# 3. span L/h sweep at fixed h (element 0.25 um x h/16)
span_rows = []
for Lum in [5, 10, 20, 50, 100]:
    t.L = Lum*1e-6; nx = int(round(Lum/0.25)); nz = 16
    a = t.solve_bfs(nx, nz)['V']; e = t.solve_bfs(nx, nz, pyro=False)['V']
    span_rows.append([Lum, Lum/1.0, nx, nz, a, e, a-e, (a-e)/VD])
t.L = L0
w('span_sweep.csv', span_rows, ['L_um', 'L_over_h', 'nx', 'nz', 'V_A', 'V_E', 'V_A_minus_V_E', 'screening_ratio'])
# 4. thickness scaling at fixed L/h (V should scale with h)
sc_rows = []
for hum in [0.5, 1.0, 2.0]:
    t.H = hum*1e-6; t.L = 10*hum*1e-6
    a = t.solve_bfs(40, 20)['V']; e = t.solve_bfs(40, 20, pyro=False)['V']
    vd = m['p3']*(DT/2)*t.H/m['k33']
    sc_rows.append([hum, vd, a, e, a/(hum), e/(hum)])
t.H = H0; t.L = L0
w('thickness_scaling.csv', sc_rows, ['h_um', 'V_D', 'V_A', 'V_E', 'V_A_per_h', 'V_E_per_h'])
print('VD', VD, 'VA', VA, 'VE', VE, 'part', prim, 'ratio', prim/VD)
print('formula s', s_formula, 'kc', kc, 'ps', ps)
print('interior', VEint, VAint, (VAint-VEint)/VD)
for r in lam_rows: print('lam', r)
for r in span_rows: print('span', r)
for r in sc_rows: print('h', r)
