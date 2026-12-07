"""Preliminary plane-strain/plane-stress screen; NOT a finite-width 3-D model.

The same rectangular 2-D BFS discretization is used in both regimes. Plane
stress is obtained by eliminating epsilon_yy pointwise from sigma_yy=0 in the
full 3-D constitutive law. The 'omit-y' counterfactual sets alpha_yy=0 before
the same reduction; it is not presented as a correct constitutive model for
BaTiO3. Case E sets the *3-D* primary p3=0 before condensation; the induced
thermal term in D_z must remain. Results include no lateral-edge 3-D solution.
"""
import argparse
import csv
import pathlib
import numpy as np
import tpfem as t


def tensors(mat, omit_y=False, primary=True):
    c11, c12, c13, c33 = (mat[k] for k in ('C11', 'C12', 'C13', 'C33'))
    C = np.array([[c11, c12, c13], [c12, c11, c13], [c13, c13, c33]])
    e = np.array([mat['e31'], mat['e31'], mat['e33']])
    alpha = np.array([mat['a1'], 0 if omit_y else mat['a1'], mat['a3']])
    p = mat['p3'] if primary else 0.0
    return C, e, C @ alpha, p


def reduced(mat, mode, omit_y=False, primary=True):
    C, e, b, p = tensors(mat, omit_y, primary)
    keep = np.array([0, 2]); cyy = C[1, 1]
    if mode == 'strain':
        return C[np.ix_(keep, keep)], e[keep], mat['k33'], b[keep], p
    if mode != 'stress':
        raise ValueError(mode)
    cy = C[keep, 1]
    return (C[np.ix_(keep, keep)] - np.outer(cy, cy)/cyy,
            e[keep] - e[1]*cy/cyy,
            mat['k33'] + e[1]**2/cyy,
            b[keep] - cy*b[1]/cyy,
            p + e[1]*b[1]/cyy)


def material_for_solver(mat, mode, omit_y=False, primary=True):
    # Encode the already-condensed in-plane operator and thermal vector in
    # the existing plane-strain assembler.  C12=0 is only an encoding device.
    C, e, k, b, p = reduced(mat, mode, omit_y, primary)
    # t.beta's second component includes 2*C13*a1 even if C12=0.
    encoding = np.array([[C[0, 0], C[0, 1]], [2*C[0, 1], C[1, 1]]])
    a = np.linalg.solve(encoding, b)
    m = dict(mat, C11=C[0, 0], C12=0., C13=C[0, 1], C33=C[1, 1],
             e31=e[0], e33=e[1], k33=k, a1=a[0], a3=a[1], p3=p)
    return m


def analytic(mat, mode, omit_y=False, primary=True):
    C, e, k, b, p = reduced(mat, mode, omit_y, primary)
    # sigma_xx=sigma_zz=D_z=0, per unit temperature increment.
    A = np.block([[C, -e[:, None]], [e[None, :], np.array([[k]])]])
    sol = np.linalg.solve(A, np.r_[b, -p])
    return -sol[2]*t.DT*t.H/2


def self_test():
    m = t.MAT
    C, e, b, p = tensors(m)
    rng = np.random.default_rng(20261207)
    for _ in range(20):
        eps = rng.normal(size=2)*1e-4
        E = rng.normal()*1e5
        theta = rng.normal()
        C2, e2, k2, b2, p2 = reduced(m, 'stress')
        eyy = (b[1]*theta + e[1]*E - C[1, [0, 2]]@eps)/C[1, 1]
        eps3 = np.array([eps[0], eyy, eps[1]])
        sig3 = C@eps3 - e*E - b*theta
        D3 = e@eps3 + m['k33']*E + p*theta
        np.testing.assert_allclose(sig3[[0,2]], C2@eps - e2*E - b2*theta, rtol=1e-12, atol=1e-6)
        np.testing.assert_allclose(D3, e2@eps + k2*E + p2*theta, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(sig3[1], 0, atol=1e-6)
    # Independently computed plane-strain contraction agrees with production.
    np.testing.assert_allclose(reduced(m,'strain')[3], t.beta(m,'full')[:2], rtol=1e-14)
    np.testing.assert_allclose(reduced(m,'strain',True)[3], t.beta(m,'simplified')[:2], rtol=1e-14)
    # Verify that the assembler's actual helper reconstructs each reduced load.
    for mode in ('strain', 'stress'):
        for omit in (False, True):
            effective = material_for_solver(m, mode, omit)
            np.testing.assert_allclose(t.beta(effective, 'full')[:2], reduced(m, mode, omit)[3], rtol=1e-13, atol=1e-8)
    # Exact 2-D baseline reproduction tests the entire encoding, not only beta.
    for case in ('A', 'E'):
        primary = case == 'A'
        direct = t.solve_bfs(16, 8, clamp='classical', pyro=primary)['V']
        coded = t.solve_bfs(16, 8, mat=material_for_solver(m, 'strain', primary=primary))['V']
        np.testing.assert_allclose(coded, direct, rtol=1e-10)
    # Plane-stress 3x3 elimination agrees with a direct full 4x4 solve.
    for primary in (False, True):
        C,e,b,p=tensors(m, primary=primary)
        A=np.block([[C,-e[:,None]], [e[None,:],np.array([[m['k33']]])]])
        direct=np.linalg.solve(A,np.r_[b,-p])
        np.testing.assert_allclose(-direct[3]*t.DT*t.H/2,analytic(m,'stress',primary=primary),rtol=1e-12)
    print('PASS independent 3-D constitutive reconstruction, beta and 4x4 interior tests; seed 20261207')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output', type=pathlib.Path, required=True)
    args=parser.parse_args()
    self_test()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    rows=[]
    for mode in ('strain','stress'):
        for omit in (False,True):
            for case in ('A','E'):
                primary=case=='A'
                m=material_for_solver(t.MAT,mode,omit,primary)
                limit=analytic(t.MAT,mode,omit,primary)
                for nx,nz in ((16,8),(32,16),(80,40)):
                    value=t.solve_bfs(nx,nz,mat=m,clamp='classical')['V']
                    row=dict(mode=mode,thermal='omit_y_counterfactual' if omit else 'full',case=case,nx=nx,nz=nz,V=value,interior_V=limit)
                    rows.append(row)
                    print(mode,row['thermal'],case,f'{nx}x{nz}',f'{value:+.12f}', 'interior',f'{limit:+.12f}',flush=True)
    with args.output.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)

if __name__=='__main__': main()
