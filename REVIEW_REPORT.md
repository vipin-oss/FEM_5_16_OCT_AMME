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
Case E = 0. The crossing is approximately W/h ~40 for nominal alpha;
it is mesh- and material-dependent, not a certified physical threshold. W/h=50 and 100 have third partial x/z meshes;
fully nested third-level lateral refinements failed the imposed memory limit.
See `results_width_refinement/README.md`, CSVs and `attempt_status.txt`.
The alpha3 sign at 300 K is undetermined by these window/model fits.
`CLAIM_LEDGER.md` separates conditional Case E and Case A statements.
The meaning and assumptions of the earlier joint ellipse are explained in
`results_width_refinement/ellipse_explanation.md`. Manuscripts not modified.

## Follow-up sensitivity and outstanding diagnostics

Nominal Case E crossing is approximately W/h ~40. A local secant diagnostic
suggests a level-1-to-level-2 shift of about 0.5 W/h; this changes x/z and
lateral mesh together. The four-point linear-fit SE of alpha3 is approximately
3.26e-6/K. Independent 3D level-1 solves at nominal alpha3 ± SE give estimated
crossings around W/h 23 and 86, respectively: interpolated estimates, not
solved zeros or physical confidence bounds. See
`results_width_refinement/sensitivity_summary.md`.

The joint ellipse and its voltage range are assumption-dependent, not for
manuscript. The 798 threshold corresponds to a Hotelling F(2,1) reference for
an estimated full covariance; 38 uses the different 2F(2,2) reference. See
`results_width_refinement/ellipse_explanation.md`.

The e=0 uniform-temperature free-block thermoelastic element patch relative
residual is 9.8e-17; the coupled free-block zero-stress, zero-D solution
checks p1+p2 with residual 7.9e-17. For the e=0 manufactured solution, 16→32
u L2/H1 rates are 3.956/2.974 for both potential orders. These are limited
verification checks, not physical validation. The e=0 check is a uniform
free-block patch, not a clamped beam analytic benchmark.

Full third lateral refinement remains NOT DONE; prior direct solves failed
memory limits and no iterative solver was tried. Partial x/z refinements are
reported explicitly as such. WP6 not undertaken. Manuscript unchanged.
