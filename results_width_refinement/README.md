# 3D width refinement and material sensitivity

These are numerical verification/sensitivity checks, not experimental
validation. `width3d.py` and the starting point for the graded solver came
from the remote revision identified in `provenance.txt`, not from `main`.
The calculations use the current checkout's `tpfem.py` material inputs.
They solve a finite 3D body with a fully fixed root, free lateral surfaces,
a grounded bottom and a single charge-free top electrode.

## Reproduction

From the repository root, install the dependencies listed in
`program/requirements.txt`, then for example:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 program/verification/width3d_graded_check.py --width 40 --level 2 --output /tmp/width40.csv
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 program/verification/width3d_graded_check.py --width 50 --level 3 --lateral-level 2 --half --output /tmp/width50third.csv
OPENBLAS_NUM_THREADS=1 python3 program/verification/alpha_window_check.py --output /tmp/alpha.csv
OPENBLAS_NUM_THREADS=1 python3 program/verification/test_graded_width.py
```

Environment: `environment.txt`. `width_*_level_1.csv` and
`width_*_level_2.csv` are full-width solves. The CSV with `half` uses
symmetry at mid-width (`u_y=0`), not an extra physical clamp on the beam;
full- vs half-domain voltage agreement is in `symmetry_checks.log`.
The lateral edge grid is symmetric, with interval growth from 0.25 h at the
free edges and middle intervals no greater than 4 h at level 1. Subsequent
lateral levels subdivide all intervals. Levels 1 and 2 also use
(nx,nz)=(20,2) and (40,4). The test checks mesh nesting and the Hex8
affine energy patch.

The requested **fully refined** level 3, with lateral level 3 and
(nx,nz)=(60,6), failed for W/h=50 and 100 at the 3.3 GB virtual-memory
limit using sparse direct factorization, even with half-width symmetry.
No voltage was produced for those attempts. Third-mesh CSVs with
`half_lateral2` hold the level-2 lateral mesh fixed and refine only x/z:
W/h=50 uses (nx,nz)=(60,6); W/h=100 uses (48,6) because (60,6)
with the same lateral mesh also exceeded the limit. They are **partial**
third refinements, not the requested full lateral mesh convergence.

Case E crossing is of the order of tens of W/h, strongly dependent on alpha3
(about 23 to 86 for ±1 SE, interpolated).
See `sensitivity_summary.md` for the estimated mesh and alpha3 sensitivity;
the saved raw sign-changing solves are not continuum certificates.
CSV residuals are linear-algebra residuals, not FE error estimates.

`alpha_window_check.csv` evaluates OLS linear slopes and quadratic local
slopes from the transcribed lattice source. Its voltage is a rounded affine
plane-strain model evaluation, not a fresh FE run. See
`ellipse_explanation.md` and `../CLAIM_LEDGER.md` for limitations.

For the e=0 thermoelastic element, uniform-temperature free-block p1+p2
identity and e=0 MMS diagnostics, see `remaining_diagnostics.log` and
`mms_e0.csv`. These numerical checks are not experimental validation.

The candidate F contour and its strict coverage limitation are in
`ellipse_explanation.md`; the sign-convention status is in
`free_block_conventions.md`. The fully constrained e=0 benchmark is in
`fully_constrained_thermal.csv`: it fixes all displacements, not just the
beam root. Level-3 diagonal-scaled MINRES at W/h=50 failed to reach the
true-residual criterion in 3000 iterations; see `iterative_level3.log`.
The iterative implementation matches the direct level-1 W/h=30 Case E voltage
within 6e-12 V, with true scaled relative residual 9.4e-11; see
`iterative_small_check.csv` and `iterative_regression.log`. This small-mesh
check does not make the unconverged level-3 result acceptable.
