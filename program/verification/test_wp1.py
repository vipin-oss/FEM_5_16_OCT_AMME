"""WP1 regression tests. Run from program/verification with project dependencies."""
import csv
from pathlib import Path
import numpy as np
import tpfem as t


def close(actual, expected, rtol=1e-9, atol=0):
    if not np.isclose(actual, expected, rtol=rtol, atol=atol):
        raise AssertionError(f'{actual} != {expected}')

# Check that the production default is exactly the classical treatment.
for kwargs in ({}, {'pyro': False}, {'piezo': False}):
    close(t.solve_bfs(16, 8, **kwargs)['V'],
          t.solve_bfs(16, 8, clamp='classical', **kwargs)['V'])

# Real zero-temperature loading, with active piezo- and pyroelectricity.
for solver in (t.solve_bfs, t.solve_q9):
    result = solver(8, 4, delta_t=0.0)
    close(result['V'], 0.0, atol=1e-14)
    close(np.linalg.norm(result['q']), 0.0, atol=1e-14)

# Zero alpha with pyro disabled is a distinct null test at nonzero temperature.
close(t.solve_bfs(8, 4, alpha_scale=0, pyro=False)['V'], 0, atol=1e-14)

# Compare all production 80x40 BFS voltages and both historical clamp cases
# against the frozen, separately generated pre-change CSV.
base = Path(__file__).resolve().parents[2] / 'results_baseline' / 'voltages_all.csv'
rows = list(csv.DictReader(base.open(newline='')))
cases = {'D': {'piezo': False}, 'A': {}, 'E': {'pyro': False}}
for clamp, label in [('classical', 'BFS classical clamp, full beta'),
                     ('all', 'BFS all-derivative root, full beta')]:
    for case, kwargs in cases.items():
        expected = float(next(r['V_volt'] for r in rows if r['model'] == label
                              and r['nx'] == '80' and r['nz'] == '40'
                              and r['case'] == case))
        actual = t.solve_bfs(80, 40, clamp=clamp, **kwargs)['V']
        close(actual, expected)
        print(f'PASS {clamp} {case}: {actual:+.15g} V')
print('PASS default clamp, zero-temperature and zero-alpha regression checks')
