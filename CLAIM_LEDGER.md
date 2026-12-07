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
| Free-block p1+p2 identity is algebraically consistent with the code signs. | `results_width_refinement/free_block_conventions.md` | S3 values: **Eklund and Karttunen SI Table S3, verified from the SI PDF**; DFT e_ij/alpha inputs unavailable and the mixed-source sign mismatch remains unresolved. Not physical validation. |

## Additional refinement status

- The nominal Case E sign change persists under partial x/z refinement;
  it remains mesh- and material-dependent, not a continuum certificate.
- Third partial meshes at W/h=50 and 100 keep level-2 lateral resolution.
  Fully nested third lateral refinement failed with direct factorization at
  the memory limit and with diagonal-scaled MINRES at its iteration limit. See `results_width_refinement/README.md` and
  `attempt_status.txt`. Do not describe these as fully converged 3D results.

## Revision-branch evidence and integration restrictions

| Claim | Evidence | Strength / restriction |
|---|---|---|
| Full 3D thermal contraction and local elastic restraint condensation are algebraically consistent; lambda=0 plane stress, lambda=1 plane strain. | `WP2_DERIVATION.md`, `WP2_EXTENSION.md`, `program/verification/test_confinement.py` | Verified within the model; lambda is not W/h. |
| Local 2D Case E zero near lambda=0.479 and analytical interior 0.474; finite-span gap decreases with L/h. | `program/verification/results_wp2/zero_crossings.csv`, `confinement_span.csv` | Numerical/analytical conditional comparison. |
| Case E negative at sampled narrow widths and positive at sampled widths 50 and 100, both two mesh levels; Case A negative throughout sampled widths/cases. | `program/verification/results_wp2/width_3d.csv`, `width_3d_extended.csv`; arena width files above | Verified numerical signs, not universal or a continuum certificate. |
| Thermal expansion window alters nominal Case E polarity; alpha3(300 K) undetermined. | `program/verification/results_wp4/material_windows.csv`, `local_alpha_diagnostic.csv`, `WP4_HIGH_RISK.md` | High-risk material sensitivity; no preferred local alpha3 established. |
| Joint ellipse is a diagnostic only, two residual degrees of freedom; excluded from manuscript. | `WP4_MATERIAL_AUDIT.md`, arena ellipse explanation | Different contour constructions do not establish physical coverage. |
| Published Pouladkhan comparison is piezoelectric verification only; thermal MMS internal. | `WP3_VERIFICATION.md`, `program/verification/results_wp3/published_benchmark.csv`, `mms.csv` | Limited; not external thermal validation. |
| External thermopiezoelectric benchmark NOT verified. Lv et al. inputs and conventions ambiguous; numerical mismatch persisted. | `WP3_THERMAL_BENCHMARK_STOP.md`, `program/verification/results_wp3/thermal_benchmark_lv.csv` | Unverified; don't tune to match. Arena fully constrained thermal diagnostic is internal, not external validation. |
| Eklund and Karttunen SI Table S3, verified from the SI PDF. | `results_wp6a/secondary_diagnostic.csv`; user confirmation | DFT e_ij/alpha inputs unavailable; the mixed-source sign mismatch remains unresolved. |
| Fully nested third lateral refinement NOT DONE. | `results_width_refinement/attempt_status.txt`, `README.md` | Partial third x/z meshes only; failed direct/MINRES full refinement. |

No universal reversal claim; no experimental validation. Manuscript revisions were made in subsequent work packages.

## WP6a preliminary additions — numerical diagnostics only

| Item | Evidence | Restriction |
|---|---|---|
| Case E at each sampled width is linear in the two thermal expansion inputs for this linear FE model. | `results_wp6a/phase_solves.csv`, `phase_coefficients.csv`; independent third solves | Max absolute nominal-combination residual 7.1e-14 V across the 3D and 2D solves. A zero ratio is computed from the basis, not a separate solve at that ratio. |
| Level-1 to level-2 nominal Case E voltages change by up to about 0.0022 V for the selected widths. | `results_wp6a/mesh_sensitivity.csv` | At near-zero voltage this can be relatively important; two meshes do not certify convergence. |
| Local-restraint interior Case E zero is near lambda=0.4736. | `results_wp6a/interior_lambda.csv`; `program/verification/wp6a_interior_secondary.py` | Conditional stress-free interior formula; lambda is not mapped to W/h. |
| Eklund and Karttunen SI Table S3, verified from the SI PDF; the mixed-source tensor combination differs. | `results_wp6a/secondary_diagnostic.csv`; user confirmation | DFT e_ij/alpha unavailable; sign mismatch unresolved. Combining DFT and measured tensors is not a valid material dataset. |

`results_wp6a/phase_case_E.pdf` interpolates between sampled widths for display
only. Alpha3(300 K) remains undetermined; crossing remains order of tens of
W/h and strongly alpha3-dependent (about 23 to 86 for ±1 SE, interpolated).
External thermal benchmark NOT VERIFIED; third lateral level and experiments
NOT DONE. WP6b drafting was subsequently authorized; these restrictions remain applicable.

## WP6c source transcription

The user confirms that all 11 Zgonik et al. (1994) Table II inputs were
verified from the PDF. The Table II values and accuracies in
`results_wp6c/zgonik_table_II_inputs.csv` are transcribed from the user's
PDF text extract (page 7), not independently inspected by the assistant.
The original Table III d transcription was corrected in WP6e below; see
`results_wp6c/zgonik_table_III_inputs.csv` for measured/fitted distinctions.
Table II c66 is recorded for completeness; the 2D model does not use it.

| WP6c item | Evidence | Restriction |
|---|---|---|
| Nine e31/e33 combinations give Case E of 0.10285–0.28412 V in 2D plane strain and -0.09240–0.10195 V at 3D W/h=40; all Case A voltages negative. | `results_wp6c/piezo_sensitivity.csv`, `solves.log`, `piezo_sensitivity.pdf` | Fixed nominal other inputs, specified meshes only; accuracies are not interpreted as a probability distribution. |
| Free-body mixed-source p2 is -59.33 (e form) or -71.54856 (d-c form) microC/m2/K; totals -400.33 and -412.54856. | `results_wp6c/free_body_diagnostic.csv`, `wp6c_sensitivity.py` | Not a consistent dataset or validation; S3 confirmed from SI Table S3; source convention unresolved, DFT tensors unavailable. |

SI PDF verification was reported by the user; the assistant did not personally inspect the SI PDF in this run.

## WP6d — e31 and alpha sensitivity

| Item | Evidence | Restriction |
|---|---|---|
| At nominal alpha, sampled 3D level-2 Case E sign-change brackets are 40–100 at e31=-1.3 and 20–40 at e31=-0.7 or -0.1 C/m2. | `results_wp6d/basis_solves.csv`, `coefficients.csv`, `brackets.csv` | Interpolated values 84.49, 39.40 and 23.27 are between sampled widths only, not solved or certified crossings. |
| Across all e31/width/mesh and plane-strain points, max absolute independent nominal vs alpha-basis residual is 7.04e-14 V. | `results_wp6d/coefficients.csv`, `postprocess.log` | Linear in thermal expansion at fixed e31; no assumed e31 linearity. |
| Level-2 nominal e31=-0.7, W/h=40 Case E is mesh-sensitive. | `results_wp6d/mesh_sensitivity.csv` | Two-level difference is not an error bound; see screening rule in README. |
| WP6a nominal alpha-basis results and WP6c W/h=40 and plane-strain values are reproduced. | `program/verification/test_wp6d.py`, `results_wp6d/verification_tests.log` | Numerical regression at 1e-9 relative tolerance. |

## WP6e — SI and Zgonik source corrections

Eklund and Karttunen SI Table S3, verified from the SI PDF (verification
reported by the user; not personally inspected by the assistant in this run).
The following p1 / p2 / total values are in microC/m²/K:

| T (K) | p1 | p2 | total |
|---:|---:|---:|---:|
| 200 | -347 | +62 | -284 |
| 250 | -357 | +68 | -289 |
| 300 | -341 | +72 | -269 |
| 350 | -324 | +76 | -249 |
| 400 | -316 | +78 | -238 |

The printed 200 K and 350 K totals differ by 1 from the sum of the printed
components; values are reproduced as reported, without replacing either.

Zgonik Table III cell is OCR-garbled in the available extract; measured d33 =
+90 +/- 5 pm/V and fitted 90 (Table I); d31 measured -32.5 +/- 2, fitted
-33.4 (Table I/III). Accuracy labels: d31 +/-2 (Table III), d33 +/-5
(text/Table I), applying to measured values, not fitted estimates. These
details were supplied by the user; the assistant did not independently
inspect those original tables in this run. The WP6c d-c diagnostic used the
fitted d31=-33.4 and d33=90, and has not been recalculated.

## WP6f introduction and source boundaries

The rewritten Introduction uses the references and the exact abstract-level
claims enumerated in `BIBLIOGRAPHY_AUDIT.md`. No new listed reference was read
in full; Anticlastic2021, Megaw1946 and KayVousden1949 are intentionally
uncited. The accessible Megaw publisher résumé does not establish opposite
signs of expansion coefficients, so that specific claim is not attributed to
it. The specific study gap is the effect of transverse confinement and
thermal expansion on microcantilever voltage polarity; it is not a claim that
no previous work exists. Full 3D thermal contraction is retained before
plane-strain reduction. Case E remains diagnostic, and verification does not
constitute experimental validation.
