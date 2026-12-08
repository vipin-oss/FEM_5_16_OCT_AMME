# WP6g figure audit

The generators were run with the tracked baseline inputs and the current solver
in a temporary directory. The stored PDFs and regenerated PDFs for Fig2,
Fig3, Fig4, Fig5, Fig9 and Fig11 produced identical page rasters at 72 dpi
and identical extracted numerical text before relabelling Fig9. This does
not by itself constitute independent verification of every field value.

| Figure | Source and comparison | Decision |
|---|---|---|
| Fig1 | `make_fig1.py`, `tpfem.py`, body material inputs: L=10 micrometres, h=1 micrometre, 10 K, grounded bottom and floating zero-charge top. Stored schematic differs in layout from regenerated schematic; numerical/model content agrees. | Insert stored PDF; do not overwrite it. |
| Fig2 | `make_figures.py`; all plotted voltage and mesh entries derive from `program/verification/results_baseline/voltages_all.csv`; plotted mesh changes are arithmetic differences of these entries. | Insert stored PDF; regeneration identical. |
| Fig3 | `make_figures.py`, baseline `unit_tests.log` and `voltages_all.csv`: p3-slope -1.690900355902579; zero and nominal endpoints from Case E and A. Intermediate points follow tested linearity. The small residual panel displays numerical roundoff, not a physical effect. | Insert stored PDF; regeneration identical. |
| Fig4 | `make_figures.py` and baseline voltage CSV: D/A/E at 80x40 -3.4386472481392962/-1.4979788139247516/+0.19345905551324877 V; 16x8 D/A/E -3.4386472481385235/-1.49731527436039/+0.19358508154218595 V. Sum D+E is computed from those bars and is not asserted to equal A. | Insert stored PDF; regeneration identical. |
| Fig5 | `make_figures.py`, solver output, field arrays. Regenerated raster identical, top potential -1.4979788139247516 V agrees with Case A. No independent stored field-array CSV or ledger values found to check all plotted field values. | **Rejected** under the user's per-value cross-check rule, despite successful reproduction. |
| Fig9 | `make_figures.py`, `results_baseline/run_checks.log`, `voltages_all.csv`, `results_wp2/confinement_screen.csv`; Case E BFS classical 80x40 full +0.1934590555135882 and omitted -0.21557261593897403 V agree with independent screen to 3.4e-13 and 2.2e-13 V respectively. Span and analytical line use frozen run log; all bars come from CSV. The original raster was reproduced exactly before the legend change. | Insert regenerated PDF with omitted transverse expansion (counterfactual) label; no change to values. |
| Fig11 | `plot_mms.py`, `results_wp3/mms.csv`; all four error norms for both potential orders and every mesh are taken directly from that CSV. The final rates agree with the verification paragraph. | Insert stored PDF; regeneration identical. |

Six figures inserted; total figure environments nine. No new result number was
introduced into the prose; `test_wp6f.py` removes only marked insertions and
explicit typography corrections before comparing the existing body with the
WP6f baseline. The figure names contain digits, which the lexical number map
inventories as identifiers, not results. Full LaTeX compilation NOT DONE.
