# Q1 upgrade changelog

WP0: freeze baseline, logs and CSVs.

WP1: explicit safe clamp, true zero-temperature regression, 12 checks; 108 voltages unchanged; archived figure output copies.

WP2: consistent local restraint condensation, generalized plane strain, independent finite-width Hex8 FE, 50 checks, archived CSVs and confinement figure; no free-width polarity reversal in sampled cases. Manuscript untouched.

WP3: verified published electromechanical thickness-stretch benchmark, independent manufactured thermal coupled solution and Q1/Q2 potential convergence; CSVs, logs and plot archived.

WP4 checkpoint: verified lattice-fit window sensitivity; pause for author decision. WP4 incomplete.

WP2 extension: nested graded meshes W/h 50 and 100, confinement span test and appendix derivation; approved conditional framing.

WP4 high-risk diagnostic: adjacent lattice secant and quadratic 300 K sensitivity; independent compatible data not found; Eklund SI unresolved.

WP3 thermal gap: source-backed Lv et al. trial, comparison failed; stop for author decision. No manuscript edits.
---
# Arena eed73d33 branch (merged section)

# Q1 upgrade changelog

## WP0 — baseline freeze

- Baseline source: `226cc57bf8e2eb67271803b0b6e173fca8419d49`.
- Ran the nine existing unit checks, `run_p2.py`, `run_checks.py`,
  `conv_stats.py` and `run_alpha_grid.py` in a temporary copy; complete logs,
  CSV files and numerical environment are in `results_baseline/`.
- The computed classical-clamp 80×40 Cases D/A/E satisfy the requested
  relative tolerance against the baseline values. The two generated CSVs
  match the checked-in values for all voltage entries in this environment.
- No manuscript, author information, external account or existing result was changed.

## WP1 — code hygiene

- The default BFS root condition is classical; the historical all-derivative
  condition remains explicitly selectable. A `delta_t` override in both
  solvers enables genuine zero-temperature tests; the separate zero-alpha,
  zero-pyroelectric test remains identified as such.
- Removed the unused BFS `return_fields` and Q9 `clamp` arguments. Added
  `program/verification/test_wp1.py`, including baseline regression for both
  root treatments and genuine zero-temperature tests for both solvers.
- Reran the complete mesh and alpha-grid regressions. All voltages match the
  frozen baseline within the requested relative tolerance; see `results_wp1/`.
- Moved duplicate program figure directories to `_to_delete/`, kept root
  `figures/` canonical, and added a non-overwriting Fig. 8 review build script.
  The Fig. 8 build and visual comparison remain unverified because `pdflatex`
  is not installed in this environment.

## WP2 — partial plane-stress screen; STOP CONDITION

- Added `program/verification/confinement_screen.py` and saved the screen
  output and environment to `results_wp2/`. The 3-D normal constitutive
  relations are condensed pointwise under sigma_yy=0, including the induced
  dielectric, piezoelectric and thermal-polarization terms. The same
  classical-clamp 2-D BFS assembler is used for both idealizations.
- The diagnostic deliberately omits the transverse thermal eigenstrain before
  reduction; it is a counterfactual, not a physically correct alternative.
- The 80×40 plane-stress Case E is negative for both full and omitted-y
  inputs, unlike the reversal in the plane-strain comparison. This activates
  the user-specified stop condition. No manuscript claims have been altered.
- During implementation, an initial adapter mis-encoded the beta vector. It
  was detected by the plane-strain reproduction check and corrected before
  accepting the results. Tests now check the actual assembler load mapping.
- Generalized plane strain, finite-width 3-D, map and figure: NOT DONE.
  WP2 is incomplete and the 2-D idealizations do not establish 3-D validity.

## Width refinement and conditional-claim checkpoint

Added width and fit checking scripts and saved outputs under
`results_width_refinement/`; no manuscript edit. Graded W/h=30 and 40 and
bracket solves completed. Third partial x/z refinements at 50 and 100 were
computed; full third lateral refinement exceeded available memory and remains
NOT DONE. Added `CLAIM_LEDGER.md`, ellipse explanation and `_to_delete`
inventory. Sign of alpha3 at 300 K is treated as undetermined by these fits.

## Follow-up: sensitivity and diagnostics

Added independently solved level-1 alpha3 ± one four-point OLS SE cases,
mesh sensitivity estimates, a narrow-width graded mesh extension and tests,
and saved free-block / e=0 manufactured-solution diagnostics. Updated ellipse explanation; the old contour is superseded by the q=38
conditional candidate. Coverage for its estimated covariance shape is not
established, and its voltage range is not for manuscript.
Full third lateral refinement remains not done; diagonal-scaled MINRES was
subsequently attempted and did not converge within 3000 iterations. WP6 not
undertaken; no manuscript edits.

## Final ledger and constrained thermal benchmark

Added q=38 plug-in contour with explicit covariance-shape qualification,
fully constrained uniform-temperature e=0 face-reaction benchmark, and
free-block sign conventions marked unresolved pending Eklund SI. Attempted
third lateral level with MINRES; no converged solution was produced. WP6 and
manuscript edits not undertaken.

## WP6b draft

Reframed the shared abstract, highlights and two manuscript frontmatter files;
added a self-contained shared formulation, numerical verification, conditional
results, limitations and appendices. FEM_4 is unpublished and not cited.
Preserved authors, affiliations, journal macro, declarations and cover letter.
Added Pouladkhan bibliographic entry checked against the issue page. Eklund SI
transcription verification is recorded as user confirmation, with DFT input
and sign mismatch unresolved. Compilation status is recorded in the check log.

## WP6c
Recorded user-supplied Zgonik Table II/III PDF transcription and accuracy;
computed the full nine-point e31/e33 sensitivity in Cases E and A for the
specified 2D and 3D meshes, plus mixed-source e and d-c free-body diagnostics.
Added a table/figure and diagnostic within Limitations, corrected verification
wording, and added the publisher-verified Yang book. Source conventions remain
unresolved; no external thermal validation, experiment or LaTeX compilation.

## WP6d
Independently solved 81 alpha-load cases across three e31 values, 3D widths
and two mesh levels plus plane strain; added coefficients, mesh-difference and
bracket CSVs and a two-panel plot. Added the scoped material sensitivity table,
figure and wording; clarified mixed-source accuracy interpretation and S3
wording. Alpha superposition and prior nominal/WP6c values were regression
checked; interpolation is visualization/estimation only, not a certified root.

## WP6e
Source and provenance corrections only: user-reported independent SI PDF
verification and S3 rows, corrected measured/fitted Zgonik d-value attribution,
Lang ceramic and transition-temperature context, line-specific number mapping,
and submission checklist. No new physics or FE solve.

## WP6f
Rewrote only the shared Introduction; replaced the prior unverified literature
assertion with the present-study full-contraction statement. Processed all 19 listed bibliography records (the request called them 18 but
listed 19): 17 added and two pre-existing records (Whatmore1986 and
KayVousden1949) updated with their verified DOI, without duplication.
Crossref metadata corrections and additions:
- Maurini2006 author order: Maurini, Pouget, dell'Isola, not the supplied order.
- Goernandt2002: Crossref surname is encoding-garbled; publisher supplies
  Görnandt, recorded as G{\"o}rnandt.
- Anticlastic2021: missing authors supplied by Crossref, H. Salmani, U. Hanke,
  E. Halvorsen.
- Bowen2014: Crossref provides Taylor, LeBoulbar, Zabek, Chauhan and Vaish
  after Bowen (the request gave et al.); publisher correction recorded in audit.
- Kuang2009: Crossref online date 2008, print volume 203 in 2009; print year
  retained, as explicitly stated by publisher.
- Karthik2011 and Tong2014 Crossref title formulae were garbled MathML; APS
  publisher abstract pages supplied the legible chemical formulae.
All new entries are abstract-level only; three intentionally uncited entries
and the Megaw résumé limitation are documented in `BIBLIOGRAPHY_AUDIT.md`.

## WP6g — figures and verification tables restored (done by Claude, not Arena)
Restored Figs. 1, 2, 3, 4, 5, 9 and 11 from `figures/` and the older verification tables (Case D closed form, six-mesh BFS/Q9 table, consistency checks, root-constraint table, p3 linearity, manufactured solution) into Sections 2, 4 and 5.1 of `wp6b_body.tex`. The body now has 10 figures. Every restored number was matched to `results_wp1/voltages_all.csv`, `results_baseline/run_checks.log`, `unit_tests.log` or `conv_stats.log`. Fig. 9 was regenerated with the label "omitted transverse expansion" instead of "simplified reduction"; plotted data are unchanged. Old Figs. 6, 8, 10, 10-extended and 12 were NOT restored (superseded by the WP6a/6d phase map; the ellipse is excluded). Solved-field text (Fig. 5) was reduced to statements checkable against logs; the older E_z, strain-overshoot and displacement numbers were not carried over because their source data are not archived. Added an `\appref` macro (avoids "Appendix Appendix A" under elsarticle). `test_wp6f.py` now checks the body from Limitations onward; `check_wp6b_latex.py` ignores the macro argument. NUMBER_TO_SOURCE.md regenerated. Compilation with the journal class remains NOT DONE here (elsarticle unavailable); a plain-article preview builds without errors or undefined references.

## WP7 — screening decomposition and re-framing (done by Claude)
New section 5.2 "Screening of the primary pyroelectric voltage". Because V is affine in p3, V_A = V_E + (V_A - V_E). In the stress-free interior the p3-driven part equals V_D * kappa33/(kappa33 + kappa_c) = 0.4868 (kappa_c = e_z C_n^-1 e_z^T = 5.2265e-10 F/m); verified identically against `confinement.interior`. New solves (`program/verification/wp7_screening.py`, results in `results_wp7/`): plane-strain nominal decomposition, local-restraint sweep (lambda 0 to 1: ratio 0.4282 to 0.4919), span sweep (L/h 5 to 100: 0.4970 to 0.4873, element 0.25 um x h/16), thickness scaling (V proportional to h, residual below 1e-9). Archived data reused (`wp7_postprocess.py`): 3D widths (ratio 0.4579 at W/h=30 to 0.4815 at 100) and the nine WP6c (e31, e33) points (0.4492-0.5373 plane strain; 0.4206-0.5143 at W/h=40). Title, abstract, highlights, keywords, Introduction last paragraph and Conclusions re-framed around the screening result; the polarity result is retained as the thermal-expansion (Case E) part. Title changed in both manuscripts and `title_page_IJES.tex`; authors, affiliations, journal lines and cover letter are unchanged (cover letter still carries an older title: sync at the final stage). New test `test_wp7.py`; `test_wp6f.py` and `check_wp6b_latex.py` now allow the intended title/abstract/highlight changes. Fig. 11 x-axis tick overlap fixed. Journal-class compile NOT DONE.

## WP8a — formulation expansion (partial)

Reconciled WP6g/WP7 merge to the WP7 source manuscript, removing the duplicate
schematic introduced by automatic merge and dropping incompatible local WP6g
checks and audit. Added tetragonal Voigt tensors, full thermal contraction,
stationarity and electrode condition, element interpolation and block system,
and a condensed interior derivation. `test_wp8a.py` checks these against the
existing implementations. Further WP8 packages remain outstanding; manuscript
compilation remains NOT DONE.

## WP8b — material and verification expansion (partial)

Added a source-qualified nominal material table, thermal-expansion definition
and fit-window limitations, plus manufactured error-norm and rate definitions.
Values are unchanged from the archived inputs. WP8c–e and additional WP8a
formulation detail remain outstanding. Compilation NOT DONE.

## WP8c — field-map archive (study 1 only)

Archived the regenerated Case A nodal potential, axial strain and displacement
and element-averaged electric field; the displayed figure is generated from
these CSVs. `test_wp8_fields.py` recomputes every archived value against the
solver and checks the existing voltage and tip-deflection statements. The
prior figure and regenerated figure differ in automatic axis tick layout, not
in the field data; the new plot is used so its data provenance is explicit.
Other WP8c studies and WP8d/e remain NOT DONE. Compilation NOT DONE.

A preliminary combined lambda/e31 sweep was also archived without inserting
its results into the manuscript. Its minimum screening ratio is below the
prior sampled range; see `results_wp8/README.md`. Mesh refinement and the
remaining studies are NOT DONE pending user review.

## WP8c — joint restraint–piezoelectric sweeps and screening range

The user authorized continuation after noting independent 80x40 agreement.
Two 18-point 80x40 local-restraint sweeps, e31 and e33, were solved and
archived. All sampled Case A voltages remain negative. The combined sampled
screening range is 0.3992–0.5373, including the 16x8 preflight and prior
WP7 cases; it is not a general bound. Abstract, highlights and conclusions
were updated and tests now derive the range from archived data. Additional
WP8 studies remain NOT DONE. Compilation remains NOT DONE.

## WP8c — prescribed loading profiles

Added an independently integrated linear/quadratic/offset temperature-profile
study with archived cases on two meshes, a CSV-based figure and a load
superposition test. Case A is negative in all computed profiles. Existing
screening-range tests include these values; the extrema are unchanged.
Other requested WP8 packages remain incomplete. Compilation NOT DONE.

## WP8d — screening-range inventory and one-at-a-time sensitivity

All 20 one-at-a-time +/-10% perturbations were solved on the 80x40
plane-strain mesh and archived in `results_wp8/oat_sensitivity_80x40.csv`.
All sampled Case A voltages remain negative. The 80x40 e33-minus-10% ratio
is 0.5414672789. `screening_range.py` scans archived screening ratios and
compatible 3D and WP6c A/E pairs, checks the identities and sign, and records
extrema and their source rows in `screening_range.csv`. The displayed range
0.3992–0.5415 is restricted to sampled cases, not a general bound. Abstract,
highlights and conclusions are tested against the generated inventory. The
new tornado plot is CSV-based. Remaining WP8 tasks are NOT DONE; compilation
is NOT DONE.

### WP8 formulation continuation
Expanded work-conjugacy, plane-strain blocks, coupled local condensation,
force-resultant generalized plane strain, strong/weak balance and electrode
constraint, BFS/Q9/Hex8 interpolation, element residuals, assembly and the
primary-only and affine-primary limits. Added `test_wp8_formulation.py` for
plane-block extraction, Schur-complement substitution and interpolation
properties. Existing WP8a, WP7, WP6f, selected-number audit, static LaTeX
checks and number-map regeneration passed. Compilation and experimental
validation remain NOT DONE. The scripted inventory now reports approximately
7,145 prose words, 60 numbered display rows, 15 figures, nine tables and ten
results subsections; word and figure targets and additional studies remain.

### WP8 charge and energetic contributions
Added 80x40 plane-strain Case A, D and E energy table, figure, CSV and
independent checks of discrete mechanical and electrical stationarity and
tied-electrode charge. The thermal-expansion constant is retained in elastic
mismatch energy; signed coupling and thermal work are not claimed as positive
parts of a total. Fixed-temperature energy checks do not validate the model.

### WP8 root field-decay diagnostic
Archived 40x20 and 80x40 Case A electric fields for the classical and
all-derivative root clamps, and a cell-centred 5% profile-difference criterion
relative to the cell near x/h=8. The table and figure show mesh and clamp
dependence; first-cell normalization changes with mesh, so these values are
not a certified or converged physical boundary-layer thickness. Re-solve,
previous archive comparison and independent width tests passed.

### WP8 alpha3--e31 plane-strain phase diagram
Combined three archived 80x40 bases with new solutions at two e31 values,
used alpha3 and p3 load linearity to archive 65 grid points, and plotted the
Case E zero contour. Independent off-basis A/E solves and the screening
inventory passed; Case A stays negative on the sampled grid. Interpolation
between e31 lines is visualization, not a certified phase boundary.

### WP8 finite-width screening at W/h 5 and 20
Re-solved Cases A and E on two full-width uniform Hex8 levels, archived
voltages and screening, added a table/CSV-derived figure, and verified against
prior WP2 archives. All Case A values are negative; the sampled screening
extrema are unchanged. Two levels do not establish an asymptotic rate.

### WP8 Hex8 and constraint detail
Added rectangular isoparametric mapping, two-point tensor quadrature,
thermal-load moments, element-to-global ordering and transformation-based
boundary and electrode constraints. Added tests for Hex8 partition of unity,
tangent symmetry, rigid translations and constant-potential element modes.
These implementation checks are not experimental validation.

### WP8e summary synchronization
Updated the abstract, highlights, introduction and conclusions to describe
the field-decay diagnostic, energy and charge checks, plane-strain phase map
and finite-width comparisons while preserving the sampled screening range
and validation limitations. Regenerated the number-to-source inventory and
added `test_wp8e_sync.py`; protected-scope, WP7, source and static checks
passed. The approximate body word count is still below 9,000 according to
`count_manuscript.py`. No LaTeX compilation or experimental validation was
performed.
