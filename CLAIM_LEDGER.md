# Conditional confinement claim ledger — not manuscript text

Inputs: prescribed 10 K linear temperature profile, original mixed-source
BaTiO3 tensors and nominal thermal coefficients, fully clamped root, free
lateral faces and equipotential electrodes. Three-dimensional Case E sets the
primary pyroelectric coefficient to zero; it is a diagnostic counterfactual.
Case A is the fully coupled response with the original primary coefficient.
None of these calculations provides experimental validation.

| Claim | Evidence | Strength / restriction |
|---|---|---|
| Under this 3D model, Case E is negative at selected narrower widths W/h=1, 5, 20 and 30. | `results_width_refinement/prior_remote_width.csv`; `width_30_level_2.csv` | Numerical, conditional; first three are imported historical outputs and last is a new graded solve. Do not infer every narrower width. |
| Under the same model, Case E is positive at sampled wider widths, including W/h=40, 50 and 100. | `results_width_refinement/width_40_level_2.csv`, `width_50_level_2.csv`, `width_100_level_2.csv` | Numerical at a single nominal material set. Near-zero results are sensitive to spatial discretization and material data. |
| Case E crossing is of the order of tens of W/h, strongly dependent on alpha3 (about 23 to 86 for ±1 SE, interpolated). | `results_width_refinement/sensitivity_summary.md` and 3D solves | Conditional, mesh-dependent numerical estimates, not solved zeros or a physical uncertainty interval. |
| Case A remains negative in the sampled full-thermal-width calculations. | `prior_remote_width.csv`, `width_*_level_2.csv` | Restricted to listed geometries and parameters; not a universal material/device claim. |
| The original 2D plane-strain omitted-transverse-expansion comparator reverses Case E sign; the consistent plane-stress counterpart does not. | `results_wp2/confinement_screen.csv`, rows at 80x40 | Conditional model comparison; omitted-y is a deliberately nonphysical counterfactual. It is not a measured change in total Case A voltage. |
| The sign of alpha3 at 300 K is undetermined by the available fitting exercise. | `results_width_refinement/alpha_window_check.csv`, `program/verification/lattice_source.csv` | Linear and quadratic local-slope models give opposite signs for these windows; this is model sensitivity, not proof of a material sign. |
| Candidate joint slope contour uses q=38. | `results_width_refinement/ellipse_explanation.md`, `ellipse_38.csv` | Only 2 residual dof; not for manuscript. Plug-in full covariance shape does not establish 95% coverage. |
| Free-block p1+p2 identity is algebraically consistent with the code signs. | `results_width_refinement/free_block_conventions.md` | Source sign conventions **UNRESOLVED** pending Eklund SI; not physical validation. |

## Additional refinement status

- The nominal Case E sign change persists under partial x/z refinement;
  it remains mesh- and material-dependent, not a continuum certificate.
- Third partial meshes at W/h=50 and 100 keep level-2 lateral resolution.
  Fully nested third lateral refinement failed with direct factorization at
  the memory limit and with diagonal-scaled MINRES at its iteration limit. See `results_width_refinement/README.md` and
  `attempt_status.txt`. Do not describe these as fully converged 3D results.
