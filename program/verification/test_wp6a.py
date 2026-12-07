"""Regression and consistency checks for completed WP6a outputs."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import confinement as c
p=Path('results_wp6a'); rows=list(csv.DictReader((p/'phase_solves.csv').open())); coeff=list(csv.DictReader((p/'phase_coefficients.csv').open()))
assert len(rows)==42 and len(coeff)==14
assert max(abs(float(r['nominal_linearity_residual_V'])) for r in coeff)<1e-10
for width in (40,50,100):
 old=list(csv.DictReader(Path(f'results_width_refinement/width_{width}_level_2.csv').open()))
 ref=next(float(r['V']) for r in old if r['case']=='E' and r['reduction']=='full')
 got=next(float(r['V']) for r in rows if r['model']=='3D' and int(r['width_h'])==width and r['level']=='2' and r['case']=='nominal')
 np.testing.assert_allclose(got,ref,rtol=1e-9,atol=1e-11)
print('PASS phase nominal against independent prior full-width 3D CSV at 40/50/100')
r=brentq(lambda lam:c.interior('E','full',lam),0,1);assert abs(r-.47356419149323253)<1e-8
print('PASS interior root and 42 basis/check solves; root',r)
