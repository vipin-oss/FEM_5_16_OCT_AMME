"""Generate an exhaustive line-numbered numeric inventory, without FE solves.
The ordered anchors are deliberately explicit; missing/moved anchors fail closed.
"""
import html,re,sys,hashlib
from pathlib import Path
body=Path('wp6b_body.tex').read_text();lines=body.splitlines()
# Each anchor begins a source range and must occur exactly once, in order.
anchors=[
('\\section{Introduction}', 'Introduction citations and exact abstract-level scope: `BIBLIOGRAPHY_AUDIT.md`, `results_wp6f/reference_checks.csv`; Nakatani lattice values: `program/verification/lattice_source.csv`.'),
('\\section{Formulation}', 'Model definition and algebra, not measurements: `program/verification/tpfem.py`, `confinement.py`, `WP2_DERIVATION.md`.'),
('\\section{Numerical method}', 'FE formulation/element description: `program/verification/tpfem.py`, `width3d.py`.'),
('\\section{Material inputs and thermal-expansion estimates}', 'Nominal material constants: `program/verification/tpfem.py`, `results_wp6c/zgonik_table_II_inputs.csv`, `results_wp6a/secondary_diagnostic.csv`; fits: `results_width_refinement/alpha_window_check.csv`. Mixed-source conditional model.'),
('\\section{Solution verification}', 'Verification overview; interior analytical crossing: `results_wp6a/interior_lambda.csv`, `program/verification/confinement.py`.'),
('\\subsection{Analytical result for Case D}', 'Closed-form Case D and FE agreement: `results_baseline/run_checks.log`, `results_baseline/unit_tests.log`, `results_wp1/voltages_all.csv`.'),
('\\subsection{Analytical stress-free interior solution}', 'Interior solution and span study: `results_baseline/run_checks.log` (sections 1), `results_wp6a/interior_lambda.csv`; classical-clamp FE span values from the same log.'),
('\\subsection{Mesh convergence}', 'Six-mesh table: `results_wp1/voltages_all.csv`; observed order and successive changes: `results_baseline/conv_stats.log`; percent differences computed from the table values.'),
('\\subsection{Numerical consistency checks}', 'Residuals: `results_baseline/unit_tests.log`, `results_baseline/run_checks.log` (sections 3 and 4).'),
('compares the element face reactions with the analytic thermal stresses', 'Constrained reaction: `results_width_refinement/fully_constrained_thermal.csv`; piezo-only check: `program/verification/results_wp3/published_benchmark.csv`, Pouladkhan2021.'),
('\\subsection{Root constraint and independent discretization}', 'Root-constraint table: `results_baseline/run_checks.log` (section 2), `results_wp1/voltages_all.csv`.'),
('\\subsection{Linearity in the pyroelectric coefficient}', 'p3 linearity: `results_baseline/unit_tests.log` (slope and residual); figure from `program/figure_code/make_figures.py`.'),
('\\subsection{Manufactured solution and independent checks}', 'MMS rates: `program/verification/results_wp3/mms.csv`, `results_width_refinement/mms_e0.csv`.'),
('For a smooth manufactured coupled problem', 'MMS rates: `program/verification/results_wp3/mms.csv`, `results_width_refinement/mms_e0.csv`.'),
('Classical and all-derivative root constraints', 'Mesh status: `results_width_refinement/README.md`, `attempt_status.txt`; third lateral level not done.'),
('\\subsection{Plane-strain reference and restraint}', 'Plane strain: `results_wp1/test_wp1.log`, `results_wp2/confinement_screen.csv`; interior: `results_wp6a/interior_lambda.csv`.'),
('Figure~\\ref{fig:cases}(a) shows the three voltages', 'Case voltages and the 16x8 sum/coupled comparison: `results_baseline/run_checks.log`, `results_wp1/voltages_all.csv`, `program/figure_code/make_figures.py`.'),
('\\subsection{Plane-strain field maps}', 'Case A field arrays and CSV-based plot: `results_wp8/field_nodes.csv`, `field_cells.csv`, `program/verification/wp8_fields.py`; 80x40 classical BFS, mixed-source inputs.'),
('For the analytical interior, Case E is approximately', 'Interior endpoints: `results_wp6a/interior_lambda.csv`.'),
('\\subsection{Screening of the primary pyroelectric voltage}', 'WP7: `results_wp7/*.csv`, `program/verification/wp7_screening.py`, `wp7_postprocess.py`, `test_wp7.py`; e31/e33 sweep from `results_wp6c/piezo_sensitivity.csv`, 3D widths from `results_width_refinement/width_*_level_2.csv`; interior formula verified identically.'),
('\\subsection{Joint restraint and piezoelectric sensitivity}', 'WP8 joint independent solves: `results_wp8/restraint_e31_80x40.csv`, `restraint_e33_80x40.csv`, `restraint_e31_preflight.csv`; aggregate range also includes `results_wp7/piezo_screening.csv`. Local restraint is not finite width.'),
('\\subsection{Influence of the prescribed temperature profile}', 'WP8 independent load quadrature and affine check: `program/verification/wp8_loading_profiles.py`, `results_wp8/loading_profiles.csv`, `loading_profiles.pdf`; prescribed temperature, not a heat solve.'),
('\\subsection{One-at-a-time material sensitivity}', 'Independent 80x40 perturbation solves and plot: `results_wp8/oat_sensitivity_80x40.csv`, `oat_tornado.pdf`, `program/verification/wp8_oat_sensitivity.py`; aggregate screening extrema: `results_wp8/screening_range.csv`.'),
('\\subsection{Plane-strain polarity in expansion and piezoelectric parameters}', '80x40 plane-strain basis, affine grid and Case E zero: `results_wp8/alpha_e31_basis.csv`, `alpha_e31_phase.csv`, `program/verification/wp8_alpha_e31.py`; interpolation between e31 lines for display.'),
('\\subsection{Root field decay and clamp sensitivity}', 'Root electric-field profiles and 5% threshold: `results_wp8/root_layer_fields.csv`, `root_layer_width.csv`, `program/verification/wp8_root_layer.py`; mesh- and criterion-dependent.'),
('\\subsection{Charge balance and energetic contributions}', 'Discrete energy decomposition and electrode residual: `results_wp8/energy_partition.csv`, `program/verification/wp8_energy.py`; plane strain per unit width.'),
('\\subsection{Finite-width calculations}', 'Nominal width values: `results_width_refinement/width_{30,39,40,50,100}_level_2.csv`; interpolated alpha sensitivity: `crossing_sensitivity.csv`, `sensitivity_summary.md`.'),
('\\subsection{Screening at two finite widths}', '3D width 5 and 20 full-mesh solves: `results_wp8/width_5_20.csv`, `program/verification/wp8_width_5_20.py`; prior comparison `program/verification/results_wp2/width_3d.csv`.'),
('\\subsection{Polarity map and mesh sensitivity}', 'WP6a basis and residual: `results_wp6a/phase_coefficients.csv`, `mesh_sensitivity.csv`, `phase_case_E.pdf`; interpolated visualization.'),
('\\subsection{Thermal-expansion sensitivity}', 'Lattice fits: `results_width_refinement/alpha_window_check.csv`, `program/verification/results_wp4/local_alpha_diagnostic.csv`, `material_windows.csv`; transition values Nakatani2016 and EklundKarttunen2023.'),
('For the Table II value', 'WP6d brackets and residual: `results_wp6d/brackets.csv`, `coefficients.csv`; e31 accuracy: `results_wp6c/zgonik_table_II_inputs.csv` (user PDF transcription).'),
('\\caption{Case E nominal voltage and alpha zero-line ratio', 'WP6d table: `results_wp6d/coefficients.csv`, `mesh_sensitivity.csv`; mesh and alpha basis: `basis_solves.csv`.'),
('\\includegraphics[width=\\textwidth]{results_wp6d/e31_polarity_map.pdf}', 'WP6d figure and bands: `results_wp6d/e31_polarity_map.pdf`, `coefficients.csv`, `postprocess.log`; interpolation visualization only.'),
('\\caption{Tetragonal lattice parameters', 'Lattice data and uncertainty: `program/verification/lattice_source.csv`; Nakatani2016 IUCr CIF https://scripts.iucr.org/cgi-bin/sendcif?bp5079sup1.'),
('\\subsection{Secondary-pyroelectric consistency diagnostic}', 'Eklund SI Table S3, PDF verification reported by user; `results_wp6a/secondary_diagnostic.csv`, `program/verification/wp6a_interior_secondary.py`; mixed-source diagnostic.'),
('\\section{Limitations}', 'Source and mesh limitations: `results_wp6c/zgonik_table_II_inputs.csv`, `results_width_refinement/attempt_status.txt`.'),
('The sensitivity to the reported Table II piezoelectric accuracies', 'WP6c nine-point table and figure: `results_wp6c/piezo_sensitivity.csv`, `program/verification/wp6c_sensitivity.py`; fixed meshes, not validation.'),
('As a mixed-source free-body consistency diagnostic', 'WP6c e/d-c values: `results_wp6c/free_body_diagnostic.csv`, `zgonik_table_III_inputs.csv`; Eklund SI PDF verification reported by user; Lang attribution via Eklund2023; original not inspected.'),
('\\section{Conclusions}', 'Synthesis: `results_wp6d/brackets.csv`, `results_width_refinement/sensitivity_summary.md`, `alpha_window_check.csv`, `attempt_status.txt`; aggregate screening range: `results_wp8/restraint_e31_preflight.csv`, `results_wp8/restraint_e31_80x40.csv`, `results_wp8/restraint_e33_80x40.csv`, `results_wp7/piezo_screening.csv`, `results_wp8/screening_range.csv`; no certified crossing.'),
('\\section{Future scope}', 'Fit and verification limitations: `results_width_refinement/alpha_window_check.csv`, `attempt_status.txt`.'),
('\\section{Condensation and interior formula}', 'Analytical model definition: `program/verification/confinement.py`, `WP2_DERIVATION.md`; symbolic subscripts and algebra, not measured values.'),
('\\section{Finite-element details}', 'FE definitions and mesh: `program/verification/tpfem.py`, `width3d_graded_check.py`, `results_wp6a/phase_solves.csv`.'),
('\\section{Material inputs}', 'Geometry, tensor and alpha/p3 inputs: `program/verification/tpfem.py`, `width3d.py`, `results_wp6c/zgonik_table_II_inputs.csv`, `results_wp6a/secondary_diagnostic.csv`; mixed-source model, Table II PDF transcription user supplied.'),
]
starts=[]
for anchor,source in anchors:
 found=[i for i,line in enumerate(lines) if anchor in line]
 assert len(found)==1,(anchor,found)
 starts.append((found[0],source))
assert all(starts[i][0]<starts[i+1][0] for i in range(len(starts)-1))
# Include digits in subscripts, citations, labels and formatting as well as
# explicit values, plus spelled-out numbers: classify rather than silently omit.
pattern=re.compile(r'\d|\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|first|second|third|half)\b',re.I)
def esc(s):return html.escape(s.strip()).replace('|','&#124;')
source=starts[0][1];idx=0;records=[]
for n,line in enumerate(lines,1):
 while idx+1<len(starts) and starts[idx+1][0]<n:idx+=1;source=starts[idx][1]
 if pattern.search(line) and not line.lstrip().startswith('%'):
  records.append((n,line,source))
output=['# Number-to-source inventory — WP6e','',
 'Generated by `program/verification/generate_number_to_source.py`; regenerate after any manuscript edit.','',
 f'`wp6b_body.tex` SHA-256: `{hashlib.sha256(body.encode()).hexdigest()}`.','',
 'Every non-comment body line containing a digit or a spelled-out number is listed below, including notation, units, citations, file names and formatting. The line text is literal LaTeX; source entries identify the relevant data, computation, external reference or model definition. A symbolic index, algebraic constant, citation year, mesh/figure identifier or formatting value is not an experimental measurement. This lexical coverage is not a scientific validation; review contextual provenance and rounding separately.','',
 'SI Table S3 PDF verification and the Zgonik Table II/III transcriptions were reported by the user; the assistant did not personally inspect those source PDFs in this run. Lang ceramic and values are attributed through Eklund; original Lang/Adkins papers not inspected. The printed S3 200 K and 350 K totals differ by 1 from sums of printed components.','',
 '| Body line | Literal line | Source / qualification |','|---:|---|---|']
for n,line,src in records:output.append(f'| {n} | <code>{esc(line)}</code> | {src} |')
output+=['','## Shared abstract and highlights','', 'Abstract and highlights report the same e31 Table II accuracy and nominal order-of-tens result: `results_wp6c/zgonik_table_II_inputs.csv`, `results_wp6d/brackets.csv`, `results_width_refinement/sensitivity_summary.md`. Screening range: `results_wp8/restraint_e31_preflight.csv`, `restraint_e31_80x40.csv`, `restraint_e33_80x40.csv`, `results_wp7/piezo_screening.csv`, `results_wp8/loading_profiles.csv`, `results_wp8/oat_sensitivity_80x40.csv`; aggregate `results_wp8/screening_range.csv` checked by `test_wp7.py`. Local coefficient near 300 K: `results_width_refinement/alpha_window_check.csv`; estimates are fit- and mesh-dependent.', '', f'Coverage: {len(records)} numeric/notation-bearing body lines inventoried. Table transcription tests are in `program/verification/test_wp6c.py`, `test_wp6d.py`, and `audit_wp6b_numbers.py`.', '']
text='\n'.join(output);out=Path('NUMBER_TO_SOURCE.md')
if '--check' in sys.argv:
 assert out.read_text()==text, 'number map is stale; rerun generator'
 print(f'PASS exact number-map regeneration; {len(records)} body lines inventoried')
else:out.write_text(text);print(f'Wrote {out}; {len(records)} body lines inventoried')
