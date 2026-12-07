# WP6e audit record

No new FE solves or physics. SI Table S3 and Zgonik corrections are reported
from user-provided verification; the assistant did not personally inspect those
PDFs in this run. Eklund main-text Lang ceramic and 396 K were cross-checked
against the article; Nakatani near 413 K was checked against its IUCr article.
The SI's 200 K and 350 K printed totals do not equal sums of the printed
components by one unit. They remain as reported; no cause is asserted.

`verification_tests.log` records no-solve existing algebra/element patch,
saved-output and static tests, plus new source and mapping checks. The existing
FE-solving tests are intentionally not rerun per user instruction; their
latest prior results are in `results_wp6d/verification_tests.log`. pdflatex
is not installed; compilation NOT DONE. Preserved pre-reconciliation workspace
is in `preserved_workspace/wp6e_pre_reconciliation.bundle` and stash; it is
not included in this commit.
