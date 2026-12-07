# WP6b number-to-source audit

Scope: every numerical *data or result statement* in `wp6b_body.tex`, plus
shared abstract/conclusion numbers. Line ranges refer to the current version
of `wp6b_body.tex`. Symbolic subscripts, algebraic constants (such as one-half
in an energy), case labels, table/figure numbers, element names and figure
layout settings are mathematical notation, identifiers or formatting, not
measured numerical results. Numbers below are rounded as in the manuscript.
Source scripts are under `program/verification/` unless otherwise stated.

| Body location / complete numerical statement | Script or primary source | Saved input/output and qualification |
|---|---|---|
| Formulation lines 37–45: thermal expansion components `(alpha1, alpha1, alpha3)` and full contraction | `tpfem.py` (`MAT`, `beta`), `confinement.py` (`inputs`) | Code-defined model and constitutive equations; subscripts are axes, not measured numbers. |
| Verification lines 122–128: interior zero **lambda=0.4736**, nearby FE zero and smaller long-span gap | `wp6a_interior_secondary.py`, `confinement.py`, `confinement_span.py` | `results_wp6a/interior_lambda.csv`; `program/verification/results_wp2/zero_crossings.csv`, `confinement_span.csv`. Interior is not the finite-root solution. |
| Verification lines 130–134: fully constrained block maximum relative face reaction error **2.1e-16** | `fully_constrained_thermal_benchmark.py` | `results_width_refinement/fully_constrained_thermal.csv`; maximum is 2.0699e-16; internal check, not external thermal validation. |
| Verification lines 134–138: electromechanical benchmark maximum **0.295%** | `published_benchmark.py` | `program/verification/results_wp3/published_benchmark.csv`, maximum relative error 0.00294945 against rounded published values; source [Pouladkhan issue page](https://www.jofamericanscience.org/journals/am-sci/jas170421/). Not a thermal benchmark. |
| Verification lines 140–145: mesh **16→32**, Q1 potential **2.019/1.001**, Q2 potential **2.976/2.008**, displacement **2.156/1.968**, **2.979/1.962** | `mms_coupled.py` | `program/verification/results_wp3/mms.csv`, 16→32 rows. Rates are L2/H1 seminorm in stated order. |
| Verification lines 144–145: e=0 displacement rates **3.956/2.974**, both potential orders | `remaining_diagnostics.py` | `results_width_refinement/mms_e0.csv`, 16→32 rows. |
| Verification lines 149–152: **two** lateral mesh levels; additional third x/z-only refinement | `width3d_graded_check.py` | `results_width_refinement/README.md`, `attempt_status.txt` and `width_*_level_3_half_lateral2.csv`; full third lateral refinement NOT DONE. |
| Results lines 159–165: **80×40**, Case D **−3.4386 V**, A **−1.4980 V**, E **+0.1935 V**, and plane-stress/omitted-y signs | `test_wp1.py`, `confinement_screen.py` | `results_wp1/test_wp1.log`, `results_wp2/confinement_screen.csv` rows at 80×40. The A and E labels do not denote additive contributions. |
| Results lines 170–172: interior Case E endpoints **−0.2530 V** and **+0.1975 V** | `wp6a_interior_secondary.py`, `confinement.py` | `results_wp6a/interior_lambda.csv`, lambda=0 and 1 rows. |
| Results lines 177–185: nominal crossing **~39–40**, order-of-tens scale, **±1 SE**, interpolated **23–86** | `width3d_graded_check.py`, `crossing_sensitivity.py` | `results_width_refinement/width_39_level_2.csv`, `width_40_level_2.csv`, `crossing_sensitivity.csv`, `sensitivity_summary.md`. Estimates are interpolated and mesh/material dependent, not solved zeros or confidence intervals. |
| Table `tab:width` lines 187–195: **30: −0.05011/−1.62468; 40: +0.00372/−1.59744; 50: +0.03953/−1.57933; 100: +0.11438/−1.54147 V**, E/A respectively | `width3d_graded_check.py` | `results_width_refinement/width_30_level_2.csv`, `width_40_level_2.csv`, `width_50_level_2.csv`, `width_100_level_2.csv`, `full` rows. |
| Polarity map lines 200–207: expansion unit **1e-6/K**, max linearity residual **7.1e-14 V**, max level-1/2 change **0.0022 V** | `wp6a_phase.py`, `wp6a_phase_plot.py` | `results_wp6a/phase_coefficients.csv`, `mesh_sensitivity.csv` and `phase_solves.log`. Unit is a chosen scale; error is not continuum error. |
| Figure `fig:phase` lines 210–217: fixed alpha1, four-point fit band, alpha3 at **300 K**, interpolation | `wp6a_phase.py`, `wp6a_phase_plot.py` | `results_wp6a/phase_case_E.pdf`, `phase_plot.log`, `phase_coefficients.csv`; user-facing figure interpolates between solved widths. |
| Thermal sensitivity lines 221–233: start **298 K**, linear alpha3 approximately **−4 to −20**, quadratic local derivative at **300 K** approximately **+6 to +10**, four-point SE **3.26e-6/K**, representative SE approximately **3–8e-6/K** | `alpha_window_check.py`, `local_alpha_diagnostic.py`, `material_uncertainty.py` | `results_width_refinement/alpha_window_check.csv`, `program/verification/results_wp4/local_alpha_diagnostic.csv`, `material_windows.csv`. The negative range is qualitative rounding of −4.344 to −20.597; the positive range rounds +5.561 to +10.207. Fit-specific SE is not uncertainty of the physical local derivative. |
| Table `tab:lattice` lines 235–250: all eight temperatures **298, 303, 323, 343, 363, 378, 388, 398 K**, each a/c value and parenthesized standard uncertainty | `lattice_source.csv`; [IUCr CIF](https://scripts.iucr.org/cgi-bin/sendcif?bp5079sup1) | `program/verification/lattice_source.csv`; Nakatani table transcription was independently compared with CIF in prior review. See `Nakatani2016` in `BIBLIOGRAPHY_AUDIT.md`. |
| Secondary diagnostic lines 254–263: **300 K**, S3 primary **−341**, secondary **+72**, total **−269**, mixed-source secondary **−59**, required alpha3 **+15.3e-6/K** | `wp6a_interior_secondary.py`; Eklund SI S3 transcription | `results_wp6a/secondary_diagnostic.csv`. S3 values verified according to user confirmation, not by direct SI inspection in this audit. Mixed-source combination is a diagnostic, not a valid material dataset. |
| Conclusions lines 289–295: width scale of **tens**, sign at **300 K**, incomplete third lateral level | `crossing_sensitivity.py`, `alpha_window_check.py`, `width3d_graded_check.py` | `sensitivity_summary.md`, `alpha_window_check.csv`, `attempt_status.txt` in `results_width_refinement/`. |
| Future scope lines 298–300: near-**300 K** independent expansion data needed | `alpha_window_check.py`, `local_alpha_diagnostic.py` | `results_width_refinement/alpha_window_check.csv`, `program/verification/results_wp4/local_alpha_diagnostic.csv`; research need, not an established new numerical result. |
| Appendix finite elements lines 338–350: Hex8, **three** displacement components/node, mesh `(nx,nz)=(20,2)` and `(40,4)`, two levels | `width3d_graded_check.py` | `results_wp6a/phase_solves.csv`; code-defined element and mesh, not external measurement. Some level-2 solves use half-width symmetry. |
| Appendix material inputs lines 358–359: **L=10 µm, h=1 µm, ΔT=10 K** | `tpfem.py` | `program/verification/tpfem.py` constants `L`, `H`, `DT`; model inputs. |
| Appendix lines 360–362: **C11=2.22e11, C12=1.08e11, C13=1.11e11, C33=1.51e11, C44=6.10e10, C66=1.34e11 Pa** | `tpfem.py` (`MAT`), `width3d.py` (`tensors`) | Model constants in scripts; Zgonik citation metadata verified, but publisher full tensor table not accessible in this audit. Numerical transcription should be checked independently before submission. |
| Appendix lines 363–364: **e15=34.2, e31=−0.7, e33=6.7 C/m²; k11=2200 epsilon0, k33=56 epsilon0** | `tpfem.py` (`MAT`, `EPS0`) | Model constants in script; bibliographic verification alone does not verify these tensor values from source. |
| Appendix lines 365–366: **alpha1=21.8e-6/K, alpha3=−4.3e-6/K, p3=−3.41e-4 C m⁻² K⁻¹** | `tpfem.py`, `material_uncertainty.py`, `wp6a_interior_secondary.py` | `program/verification/results_wp4/material_windows.csv`, `results_wp6a/secondary_diagnostic.csv`; nominal mixed-source inputs, not established local sign or validated combined material. |
| Shared `abstract.tex`: local coefficient near **300 K**, width scale **tens** | `alpha_window_check.py`, `crossing_sensitivity.py` | `results_width_refinement/alpha_window_check.csv`, `sensitivity_summary.md`; fit and mesh restrictions above. |

Citation metadata is separately checked in `BIBLIOGRAPHY_AUDIT.md`. Numerical
mapping confirms provenance, not that all source constants or all rounding are
independently validated. One table uncertainty was corrected: at 363 K,
`a=3.9981(2)` was changed to `3.9981(1)` to match the IUCr CIF and saved CSV.
The central lattice value and computational outputs did not change.

A selected machine-readable transcription check, including all eight lattice
rows and their uncertainties, is in `results_wp6b/numerical_audit.log`
(script `program/verification/audit_wp6b_numbers.py`). The table above is a
manual complete statement inventory; the automated test covers a subset of
numerical statements and is not an independent recreation of the FE solves.

## WP6c
Piezoelectric sensitivity table and figure: `results_wp6c/piezo_sensitivity.csv`
and `program/verification/wp6c_sensitivity.py`; numerical values rounded for
publication. Table II/III inputs and accuracy: user-supplied PDF text extract
in `results_wp6c/zgonik_table_II_inputs.csv` and `zgonik_table_III_inputs.csv`;
not independently inspected. Free-body diagnostic and required alpha3 values:
`results_wp6c/free_body_diagnostic.csv` and the same script. Eklund S3 and
main-text/Lang context as described in `results_wp6c/README.md`.

## WP6d
`results_wp6d/basis_solves.csv` and `coefficients.csv`: 3 e31 × 4 widths ×
2 3D mesh levels × 3 alpha loads, plus 3 × 3 plane-strain loads; manuscript
table uses level-2 and plane-strain rows. `brackets.csv`: sampled sign-change
brackets and interpolated, not solved, crossings. `mesh_sensitivity.csv`:
level differences and explicit near-zero flag. `postprocess.log`: alpha
linearity residual and fitted slope/SE. See `program/verification/wp6d_sweep.py`
and `wp6d_postprocess.py`, and WP6c user-supplied Table II extract for e31
accuracy. Fit SE is conditional, not a local-derivative physical uncertainty.
