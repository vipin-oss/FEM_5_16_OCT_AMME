# Number-to-source mapping — WP6a only, no manuscript drafted

All locations below refer to preliminary WP6a outputs. Manuscript locations
are NOT APPLICABLE until an author-approved WP6b draft exists.

| Preliminary location / quantity | Script | Data/output |
|---|---|---|
| Case E basis coefficients, boundary ratios, nominal voltages and linearity residuals at sampled 3D widths and 2D limits | `program/verification/wp6a_phase.py`, `wp6a_phase_plot.py` | `results_wp6a/phase_solves.csv`, `phase_coefficients.csv`, `phase_solves.log` |
| Mesh-level changes | `program/verification/wp6a_phase_plot.py` | `results_wp6a/mesh_sensitivity.csv` |
| Four-point alpha3 slope/SE and phase visualization | `program/verification/wp6a_phase_plot.py` | `program/verification/lattice_source.csv`, `results_wp6a/phase_plot.log`, `phase_case_E.pdf` |
| Local-restraint interior lambda curve, zero and endpoints | `program/verification/wp6a_interior_secondary.py`, `confinement.py` | `results_wp6a/interior_lambda.csv`, `interior_secondary.log` |
| Secondary consistency diagnostic | `program/verification/wp6a_interior_secondary.py`, `tpfem.py` | `results_wp6a/secondary_diagnostic.csv`; S3 values are user-provided transcription, independently unverified in this run |
| Existing alpha-window range and crossing estimates | `program/verification/alpha_window_check.py`, `crossing_sensitivity.py` | `results_width_refinement/alpha_window_check.csv`, `sensitivity_summary.md` |

Reproduction and qualifications: `results_wp6a/README.md`. A later manuscript
number must additionally be mapped to its exact manuscript section and table.

## WP6b manuscript draft

Both manuscripts input `wp6b_body.tex`; the shared abstract is `abstract.tex`.
The numerical references below use the script and saved output, not a newly
invented value. All values are rounded from the cited source.

| Manuscript location | Script / source | Saved output |
|---|---|---|
| Formulation/loading and Appendix material constants | `program/verification/tpfem.py`, `width3d.py` | script constants; `results_width_refinement/provenance.txt` |
| Verification: lambda zero and endpoints | `wp6a_interior_secondary.py`, `confinement.py`, `confinement_span.py` | `results_wp6a/interior_lambda.csv`, `program/verification/results_wp2/zero_crossings.csv`, `confinement_span.csv` |
| Verification: constrained thermal residual | `fully_constrained_thermal_benchmark.py` | `results_width_refinement/fully_constrained_thermal.csv` |
| Verification: Pouladkhan discrepancy | `published_benchmark.py` | `program/verification/results_wp3/published_benchmark.csv`; source issue https://www.jofamericanscience.org/journals/am-sci/jas170421/ |
| Verification: MMS rates and e=0 rates | `mms_coupled.py`, `remaining_diagnostics.py` | `program/verification/results_wp3/mms.csv`, `results_width_refinement/mms_e0.csv` |
| Results: plane-strain D/A/E, omitted-y and plane stress | `test_wp1.py`, `confinement_screen.py` | `results_wp1/test_wp1.log`, `results_wp2/confinement_screen.csv` |
| Results: finite-width Case E and A table | `width3d_graded_check.py` | `results_width_refinement/width_{30,40,50,100}_level_2.csv` |
| Results: nominal width scale and material perturbation | `width3d_graded_check.py`, `crossing_sensitivity.py` | `results_width_refinement/sensitivity_summary.md`, `crossing_sensitivity.csv` |
| Results: basis map, linearity and mesh changes | `wp6a_phase.py`, `wp6a_phase_plot.py` | `results_wp6a/phase_solves.csv`, `phase_coefficients.csv`, `mesh_sensitivity.csv`, `phase_case_E.pdf` |
| Results: raw lattice data and alpha windows / SEs | `alpha_window_check.py`, `local_alpha_diagnostic.py`, `material_uncertainty.py` | `program/verification/lattice_source.csv`, `results_width_refinement/alpha_window_check.csv`, `program/verification/results_wp4/local_alpha_diagnostic.csv`, `material_windows.csv` |
| Results: Eklund SI and mixed-source diagnostic | `wp6a_interior_secondary.py` | `results_wp6a/secondary_diagnostic.csv`; SI transcription verified according to user confirmation, not independently inspected in this session |

Pouladkhan article bibliographic entry checked against the official issue page;
Nakatani CIF source was checked in the prior review. Eklund article metadata
is corroborated by https://aaltodoc.aalto.fi/items/c0a262b6-833e-48c5-815f-569a07fb3eee.

The nominal width description in Results is grounded in actual level-2
sign-changing solves `results_width_refinement/width_39_level_2.csv` and
`width_40_level_2.csv`; it is not a continuum crossing. The \(\pm1\) SE
width estimates use only the local secant calculations documented in
`results_width_refinement/sensitivity_summary.md`.
