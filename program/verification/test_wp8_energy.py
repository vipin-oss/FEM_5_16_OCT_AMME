"""Regenerate energy scalars and test stationarity, charge, signs and manuscript table."""
import csv
from pathlib import Path
import numpy as np
from wp8_energy import calculate
import tpfem as t
rows=list(csv.DictReader(open('results_wp8/energy_partition.csv')))
assert [r['case'] for r in rows]==['A','D','E']
for row in rows:
    actual=calculate(case=row['case'])
    for key,value in actual.items():
        if key not in ('case','mechanical_balance_J_per_m','electric_balance_J_per_m','top_charge_C_per_m'):
            np.testing.assert_allclose(float(row[key]),value,rtol=1e-8,atol=1e-18)
    assert abs(actual['mechanical_balance_J_per_m'])<1e-15
    assert abs(actual['electric_balance_J_per_m'])<1e-17
    assert abs(actual['top_charge_C_per_m'])<1e-17
    assert actual['elastic_mismatch_J_per_m']>0 and actual['dielectric_J_per_m']>0
    if row['case']=='A': assert actual['V_V']<0
    if row['case']=='D':
        assert actual['coupling_J_per_m']==0
        np.testing.assert_allclose(actual['V_V'],t.MAT['p3']*t.DT*t.H/(2*t.MAT['k33']),rtol=1e-9)
    if row['case']=='E': assert actual['primary_work_J_per_m']==0
    text=Path('wp6b_body.tex').read_text()
    for k in ('elastic_mismatch_J_per_m','dielectric_J_per_m','thermal_work_J_per_m'):
        assert f'{float(row[k])*1e8:.4f}' in text
print('PASS energy archives, stationarity, tied charge, analytical D and table')
