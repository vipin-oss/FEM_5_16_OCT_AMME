# Q1 upgrade review report
WP0: reproduced frozen baseline; nine original tests passed. WP1: 12 checks passed, zero difference in 108 voltage rows. Historical figures archived; visual regeneration pending. WP2: local restraint and GPS/3D solves completed; local-reduction Case E polarity crosses near lambda=0.479, but no reversal in tested free-width 3D geometries. The total coupled voltage remains negative. See WP2_DERIVATION.md and results_wp2. Current result is model-conditional and not experimental validation. WP3–7 pending.

WP3: published exact electromechanical reference matched within 0.295% (rounded source). Fully coupled thermal MMS shows electric H1 rate ~1 for Q1 and ~2 for Q2; displacement H1 remains ~2. Jiang/Li thermal numerical benchmark could not be read; no claim made. WP4–7 pending.

WP4 checkpoint: same-source five-point fit reverses nominal Case E sign; sensitivity evidence, not proof of local 300 K coefficient. SI unavailable. See WP4_MATERIAL_AUDIT.md. WP4 incomplete, WP5–7 not started; author decision required.

WP2 extension: 3D nominal Case E positive at W/h 50 and 100 (both meshes), omitted-y negative; Case A stays negative. Finite-span gap decreases with L/h. See WP2_EXTENSION.md.

WP4: diagnostic complete as scoped; local 300 K coefficient not identifiable from available sparse points, independent compatible dataset not found, Eklund SI pending. WP4_HIGH_RISK.md.

WP3 gap: published thermal-only piezoelectric comparison attempted with Lv et al. (2021), but discrepancy large and exact setup unresolved; NOT VALIDATED. See WP3_THERMAL_BENCHMARK_STOP.md. MMS rate explanation pending under stop condition.
---
# Arena eed73d33 branch (merged section)

# Q1 upgrade review report

## WP0 — baseline

The nine existing tests passed. All four requested verification scripts ran
successfully from an isolated copy; see `results_baseline/` for logs, output
and environment. The 80×40 classical-clamp results are D =
−3.4386472481392962 V, A = −1.4979788139247516 V and E =
+0.19345905551324877 V, matching the requested values within 1e-9 relative.
These are numerical regression checks, not external validation.

## WP1 — code hygiene

The nine baseline unit checks and new `test_wp1.py` checks passed. All
108 mesh-regression rows and 9 alpha-grid rows matched their pre-change
voltage values within 1e-9 relative; logs and CSVs are in `results_wp1/`.
The actual zero-temperature increment test is distinct from zero expansion
with pyro disabled. The production default is the classical clamp; historical
all-derivative runs are explicit. Duplicate figure directories were preserved
under `_to_delete/`. A review-build script exists for Fig. 8, but its build
and comparison with the manuscript PDF were not performed: `pdflatex` is
not installed. No scientific claim or manuscript number was changed.

## Remaining work

WP2–WP7: NOT DONE. No new physical conclusions are established by WP1.

## WP2 — preliminary plane-stress screen (incomplete; stop condition)

`program/verification/confinement_screen.py` compares the plane-strain and
plane-stress idealizations using the same 2-D BFS implementation, classical
clamp and baseline inputs. For the omission counterfactual it sets the y-axis
thermal expansion to zero before constitutive reduction. In plane stress this
is a clearly defined counterfactual; it is not a free-edge 3-D solution or a
validated physical material model. For Case E, the 3-D primary coefficient
is set to zero *before* condensation, retaining the induced polarization term.

At 80×40 the computed full / omitted-y voltages in volts are:

| Regime | Case A full | Case A omitted y | Case E full | Case E omitted y |
|---|---:|---:|---:|---:|
| Plane strain | -1.497978813925 | -1.907010485377 | +0.193459055513 | -0.215572615939 |
| Plane stress | -1.725785938189 | -1.659891527560 | -0.253309265550 | -0.187414854921 |

These are preliminary 2-D FE computations, not validated finite-width
predictions. Both plane-stress Case E values are negative, so the omitted-y
comparison does **not** reverse the Case E sign in that model. Case A stays
negative in both regimes for these inputs. This meets the user's explicit
stop example; no manuscript text has been changed pending author direction.

Independent checks reconstruct full 3-D normal stress and electric
displacement after elimination, compare the plane-strain beta vector with the
existing helper, reproduce the classical-clamp plane-strain FE baseline, and
compare the plane-stress interior limit with a direct 4×4 solve. The values at
16×8, 32×16 and 80×40 and the interior values are in the CSV; this limited
mesh sequence is not a full convergence/error analysis. An initial adapter
mis-encoded the second thermal-load component; the detection and correction
are recorded in the changelog. The retained outputs are the corrected rerun.

**NOT DONE:** generalized plane strain, finite-width 3-D, confinement map,
figure, external benchmark, material verification, manuscript revisions,
compiled PDF and final audit. No inference is made about real device polarity.

## Subsequent width-refinement and material-sensitivity checkpoint

Added W/h=30 and 40 graded 3D solves, and solved additional widths around
Case E = 0. The Case E crossing is of the order of tens of W/h, strongly dependent on
alpha3 (about 23 to 86 for ±1 SE, interpolated). W/h=50 and 100 have third partial x/z meshes;
fully nested third-level lateral refinements failed the imposed memory limit.
See `results_width_refinement/README.md`, CSVs and `attempt_status.txt`.
The alpha3 sign at 300 K is undetermined by these window/model fits.
`CLAIM_LEDGER.md` separates conditional Case E and Case A statements.
The meaning and assumptions of the earlier joint ellipse are explained in
`results_width_refinement/ellipse_explanation.md`. Manuscripts not modified.

## Follow-up sensitivity and outstanding diagnostics

Case E crossing is of the order of tens of W/h, strongly dependent on alpha3
(about 23 to 86 for ±1 SE, interpolated). A local secant diagnostic
suggests a level-1-to-level-2 shift of about 0.5 W/h; this changes x/z and
lateral mesh together. The four-point linear-fit SE of alpha3 is approximately
3.26e-6/K. Independent 3D level-1 solves at nominal alpha3 ± SE give estimated
crossings around W/h 23 and 86, respectively: interpolated estimates, not
solved zeros or physical confidence bounds. See
`results_width_refinement/sensitivity_summary.md`.

The requested q=38 candidate F contour and its voltage range are
assumption-dependent, only two residual dof, and not for manuscript. Since
the full paired covariance shape is estimated from the same residuals, the
2F(2,2) construction does not by itself establish joint 95% coverage. See
`results_width_refinement/ellipse_explanation.md`.

The e=0 uniform-temperature free-block thermoelastic element patch relative
residual is 9.8e-17; the coupled free-block zero-stress, zero-D solution
checks p1+p2 with residual 7.9e-17. For the e=0 manufactured solution, 16→32
u L2/H1 rates are 3.956/2.974 for both potential orders. These are limited
verification checks, not physical validation. The e=0 check is a uniform
free-block patch, not a clamped beam analytic benchmark.

Full third lateral refinement remains NOT DONE; direct solves failed the
memory limit and diagonal-scaled MINRES at W/h=50 failed to converge within
3000 iterations (true scaled relative residual 0.0224). Partial x/z refinements are
reported explicitly as such. WP6 not undertaken. Manuscript unchanged.

## Fully constrained thermal benchmark and source-sign status

For e=0, uniform ΔT=10 K and all displacements constrained, the analytical
normal stresses are −67.167, −67.167 and −41.903 MPa. Hex8 face reactions
match the analytic values to at worst 2.1e−16 relative. This is an all-DOF
constraint benchmark, not a root-only cantilever or device validation.
See `results_width_refinement/fully_constrained_thermal.csv`.

The free-block p1+p2 identity is consistent with the stated code convention,
but correspondence to Eklund source signs remains UNRESOLVED pending its SI.
See `results_width_refinement/free_block_conventions.md`. WP6 not undertaken.

## WP6a preliminary computations (no manuscript draft)

Added 42 independent basis/nominal FE solves spanning six 3D widths, two
mesh levels and the 2D plane stress/strain limits. Case E nominal-combination
residuals are at most 7.1e-14 V. Full and half-width level-2 nominal results
match prior full-width outputs at widths 40, 50 and 100. The greatest
level-1-to-level-2 nominal-voltage change in the sampled widths is about
0.0022 V; this is not a continuum error bound. See `results_wp6a/`.

The local interior formula returns lambda=0.473564...; no mapping from lambda
to width is implied. The provided Eklund S3 values and the nominal mixed-source
tensor diagnostic are inconsistent; the S3 numbers were supplied by the user
and were not independently source-verified in this run. DFT inputs NOT
AVAILABLE. The phase diagram interpolates between sampled widths solely for
visualization, and its bands use the four-point fit SE conditionally.
External thermal benchmark NOT VERIFIED; third lateral level and experimental
validation NOT DONE. `NUMBER_TO_SOURCE.md` maps preliminary numbers to outputs.
WP6b manuscript work has not started, pending user review.

## WP6b draft checkpoint

Both manuscript frontmatter files now input the same self-contained WP6b body;
abstract and highlights are reframed around conditional Case E polarity and
sampled Case A. The weak form, element description, local condensation and
interior formula are included. FEM_4 is unpublished per user and is not cited;
author overlap/disclosure decision remains open. The supplied Eklund S3 values
are confirmed independently per the user; this session did not inspect the SI
and DFT material inputs remain unavailable. The sign discrepancy is unresolved.

The paper retains [ref needed] for a literature-use claim on the omitted
expansion, and treats the phase figure as interpolated. Manuscript numbers are
mapped in NUMBER_TO_SOURCE.md. No authors, affiliations, journal macro,
funding, declarations or cover-letter wording were changed. Numerical
verification is not experimental validation; the external thermal benchmark
and full third lateral level remain incomplete.

LaTeX compilation: NOT DONE (`pdflatex`/BibTeX unavailable). The static
brace, environment, label/reference, citation-key, figure-path and protected
metadata checks are in `results_wp6b/latex_static.log`; these are not a
substitute for a LaTeX build or editorial review.

## Citation and numerical-provenance audit

The four distinct cite keys were compared against publisher or institutional
records; bibliographic details and the accessible-source limits are in
`BIBLIOGRAPHY_AUDIT.md`. The cited entries were retained unchanged. The
Introduction contains one separate `[ref needed]` placeholder. The expanded
`NUMBER_TO_SOURCE.md` inventories the numerical statements in the shared body;
selected transcription checks are in `results_wp6b/numerical_audit.log`.
`CLAIM_CROSSCHECK.md` records the abstract/conclusion comparison with the
ledger. No abstract/conclusion claim was found unsupported when its existing
sampled/model-specific qualifications are retained. Bibliographic metadata
verification does not by itself verify source tensor values. The manuscript
table had one uncertainty typo: at 363 K, a was
3.9981(2) but both the CIF and saved CSV give 3.9981(1). The table entry was
corrected; its central value, computed inputs, results, and bibliography
were not changed.

## WP6d scope and verification

The e31/thermal-expansion sweep gives level-2 sign-change brackets of 40–100,
20–40 and 20–40 at e31 -1.3, -0.7 and -0.1 C/m2. The nominal e31 result and
WP6a/WP6c reference outputs pass numerical regression; there is no observed
contradiction to the conditional order-of-tens width scale. The interpolated
estimates are not certified roots. Mesh differences and the near-zero screening
criterion are recorded; two levels do not establish 3D convergence. The
manuscript additions are limited to the requested abstract, highlights,
conclusions, thermal-expansion sensitivity and limitations wording; metadata
and cover letter are unchanged. External thermopiezoelectric benchmark,
experiments, third-level lateral refinement and compilation remain not done.
