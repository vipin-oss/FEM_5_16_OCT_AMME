# WP6c material sensitivity and diagnostic

Table II and III records are the user's supplied PDF text extract; the assistant
has not independently inspected the pages. Table II accuracy is reproduced as
reported, without assuming it is a standard error or assigning coverage.

`piezo_sensitivity.csv` contains independently assembled 3 x 3 e31/e33
combinations, all other inputs nominal, full thermal expansion, for Cases E
(primary p3=0) and A (p3=-341 microC/m2/K). The plane-strain classical-root
80 x 40 BFS mesh and the W/h=40 level-2 graded 3D half-width symmetric mesh
(nx=40, nz=4, free outer lateral edge) use the same implementations as WP6a.
The 3D residual is the scaled reduced-system residual. No full third lateral
refinement or uncertainty distribution is implied. The figure connects solved
points for display, not additional FE solves.

`free_body_diagnostic.csv`: p2=e31*(2 alpha1)+e33*alpha3; d-c form uses
E=0 and e31=d31*(c11+c12)+d33*c13, e33=2*d31*c13+d33*c33.
The d-c diagnostic uses fitted d31=-33.4 and d33=90, not independent inputs to the
FE sensitivity; measured/fitted provenance and accuracy labels are corrected in
`zgonik_table_III_inputs.csv` and `CLAIM_LEDGER.md`; e and d-c forms need not coincide after rounding and measurement.
The diagnostic uses alpha1=21.8 and alpha3=-4.3 in micro/K and p1=-341 in
microC/m2/K. Eklund S3 -341, +72, -269 are verified from the SI PDF, as reported by the user;
Eklund main text reports -270 and its cited Lang et al. range -180 to -230;
Lang original was not inspected. These are mixed-source consistency checks,
not a consistent material dataset, validation or a resolved sign convention.
DFT e and alpha inputs were not available. The target +72 is illustrative.

Run: `PYTHONPATH=/tmp/fem6-deps:program/verification PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python program/verification/wp6c_sensitivity.py`.

Checks: `verification_tests.log` records baseline, confinement, graded mesh,
WP1, WP6a, WP6c, numerical audit and static LaTeX checks. A LaTeX compiler is
not installed, so no compiled manuscript was produced. Experiments, external
thermal benchmark verification and full third-level lateral refinement remain
not done.
