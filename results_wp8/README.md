# WP8 status

WP8a is in progress. The full 4mm matrices, engineering shear convention,
thermal contraction, variational/electrode statement, element blocks,
interpolation, scaling and interior derivation are added. The model remains
conditional and experimental validation and manuscript compilation are NOT
DONE. `test_wp8a.py` checks the matrix/condensation and Hermite algebra against
the implementation. This is not completion of the full WP8 request: expanded
material/verification and parametric studies WP8b–WP8e remain outstanding.
The inherited WP7 data are not re-run or claimed as new WP8 data.

WP8b adds the material provenance table and error/rate definitions. Numerical
values remain the existing inputs and archived MMS results; `test_wp8b.py`
compares the material entries to solver constants and recomputes the rates.
The complete requested expansion and new parametric studies are not yet done.

WP8c study 1 only: `wp8_fields.py` solves the plane-strain Case A model and
writes `field_nodes.csv`, `field_cells.csv` and `field_maps.pdf`. The plot is
read back from the CSVs. `test_wp8_fields.py` repeats the solve and compares
every archived plotted scalar. The earlier figure has a different automatic
x-axis tick arrangement; no data change is implied. WP8c studies 2–5 and all
WP8d and WP8e tasks remain NOT DONE.

Preliminary combined restraint/e31 preflight: `wp8_restraint_e31_preflight.py`
and `restraint_e31_preflight.csv` use a 16x8 mesh, local restraint and the
existing e31 sensitivity values. At lambda=0 and e31=-1.3 C/m² the screening
ratio is 0.3992472762, below 0.42 by 0.02075 (about 4.9% relative to 0.42).
Case A remains negative at all preflight points. This is a new combined
parameter set, not a contradiction of the explicitly limited WP7 sampled
range; the mesh has not been refined. It is flagged for user review under the
screening-ratio guardrail before any manuscript claim is made about this sweep.
