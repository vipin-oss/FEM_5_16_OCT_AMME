# WP6d: e31, thermal expansion, and Case E polarity

`basis_solves.csv` records 81 independent solves: alpha basis (1,0), (0,1)
and independent nominal (21.8,-4.3), in 10^-6/K, for each of three e31
values, four widths, and two 3D levels, plus three plane-strain solves at
each e31. e33=6.7 C/m2 and all other inputs remain nominal. Each value of
e31 is reassembled and solved: linearity in e31 is not assumed. Level 1 is
full width (20 x graded ny x 2); level 2 is symmetry half-width (40 x graded
ny x 4) with outer lateral face free. The classical-root plane-strain mesh is
80 x 40. Exact grid sizes and 3D scaled residuals are in the solve CSV.

`coefficients.csv` lists V=a alpha1_hat+b alpha3_hat, independent nominal
voltage and residual, and -a/b. Alpha3 zero is -21.8*a/b. The maximum
absolute nominal-versus-basis residual is 7.0361e-14 V; this verifies alpha
superposition for these solved points, not linearity in e31.

`mesh_sensitivity.csv` compares level 2 minus level 1 for every sampled
3D combination, including zero-line ratios. Operationally the near-zero flag
means |V_level2| <= 5 |V_level2-V_level1| or opposite mesh-level signs; it
is a screening convention, not an error bound. Near-zero values are mesh
sensitive. Two mesh levels do not establish convergence.

`brackets.csv` reports sign changes between sampled level-2 widths and linear
interpolation of the nominal voltages between them. Interpolated crossings are
not FE solves or certified roots; absence of a bracket would not prove absence
of a crossing. The figure connects solved widths for visualization only and
shows zero-alpha3 computed from the basis at each sample. The two ±1 SE bands
are centered on the four-point linear slope and on nominal alpha3; the fit SE
is not physical uncertainty for the local derivative near 300 K.

Reproduce from repo root with dependencies available:
```
export PYTHONPATH=/tmp/fem6-deps:program/verification PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python program/verification/wp6d_sweep.py
python program/verification/wp6d_postprocess.py
python program/verification/test_wp6d.py
```
The lattice fit and source transcriptions are recorded in WP6a/WP6c. No
external thermopiezoelectric validation, experiment, third-level lateral
refinement, or manuscript compilation was performed.
