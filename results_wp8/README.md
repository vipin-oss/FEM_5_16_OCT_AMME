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
