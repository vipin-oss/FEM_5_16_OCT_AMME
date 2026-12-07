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
