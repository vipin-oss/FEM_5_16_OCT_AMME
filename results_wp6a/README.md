# WP6a preliminary calculations — not manuscript

The 3D Case E basis is calculated at sampled W/h = 1, 5, 20, 40, 50 and 100,
with two nested graded mesh levels. Full 3D thermal expansion contraction and
p3=0 are used. Level 1 uses the full width; level 2 uses the symmetry half
(u_y=0 at center), with free lateral edges. At each configuration the three
independent FE solves use (alpha1,alpha3) in 10^-6/K units: (1,0), (0,1)
and (21.8,-4.3). Level 2 also uses (nx,nz)=(40,4); level 1 uses (20,2).
The 2D plane-strain and plane-stress limits are separate 80x40 BFS solves,
not extra width samples. See `phase_solves.csv`, `phase_coefficients.csv` and
`phase_solves.log` for voltages, actual FE grids and residuals. All results
are conditional verification, not experimental validation.

`phase_case_E` fixes alpha1=21.8e-6/K. Between sampled width points, basis
coefficients and hence contours are linearly interpolated for visualization;
no interpolated points are claimed as solved meshes and the figure is not a
certified phase boundary. Dots use the direct 3D basis at each sampled width.
The nominal alpha3 line and nominal ±SE band use the SE estimated from the
four-point linear fit; the separately centered four-point slope ±SE band is
conditional on the same fit. SE is not uncertainty for the local 300 K
physical derivative. 2D results must not be mapped to a width.

For the interior formula, `wp6a_interior_secondary.py` evaluates the exact
linear system in `confinement.interior`: M=[C*,-e*^T; e*,k*] on active xx,
zz and z-electric components, right hand side [beta*,-p*], with full
condensed constitutive blocks; voltage is -E_z DeltaT h/2 for the linear
thermal profile. Local lambda is not a function of W/h in this work.

Secondary diagnostic: Eklund and Karttunen SI Table S3 was verified from the SI PDF, as reported
by the user; the assistant did not personally inspect the PDF in this run. The e/alpha inputs are from
the mixed-source nominal code; this is a consistency diagnostic, **not a
valid combined material dataset or physical validation**. Eklund DFT e_ij and
alpha values from the main paper: NOT AVAILABLE in this run. External thermal
benchmark NOT VERIFIED; third lateral refinement and experiments NOT DONE.
