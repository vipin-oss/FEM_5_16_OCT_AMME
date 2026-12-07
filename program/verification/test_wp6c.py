"""Check saved WP6c outputs, nominal baseline and diagnostic identities."""
import csv, math
from pathlib import Path
p=Path('results_wp6c')
r=list(csv.DictReader((p/'piezo_sensitivity.csv').open()))
assert len(r)==36
assert len({(x['model'],x['case'],x['e31_C_m2'],x['e33_C_m2']) for x in r})==36
assert all(float(x['scaled_relative_residual'])<1e-8 for x in r if x['model']=='3D_W_h_40')
nom={(x['model'],x['case']):float(x['voltage_V']) for x in r if float(x['e31_C_m2'])==-.7 and float(x['e33_C_m2'])==6.7}
phase=list(csv.DictReader(open('results_wp6a/phase_solves.csv')))
for model,phase_model in [('plane_strain','plane_strain'),('3D_W_h_40','3D')]:
 expected=next(float(x['V']) for x in phase if x['model']==phase_model and x['case']=='nominal' and (phase_model!='3D' or (float(x['width_h'])==40 and int(x['level'])==2)))
 assert math.isclose(nom[model,'E'],expected,rel_tol=1e-9,abs_tol=1e-12)
d=list(csv.DictReader((p/'free_body_diagnostic.csv').open()))
for x in d:
 e31=float(x['e31_effective_C_m2']);e33=float(x['e33_effective_C_m2']);a1=float(x['alpha1_micro_per_K']);a3=float(x['alpha3_micro_per_K']);p2=2*e31*a1+e33*a3
 assert math.isclose(float(x['p2_microC_m2_K']),p2,abs_tol=1e-10)
 assert math.isclose(float(x['total_microC_m2_K']),-341+p2,abs_tol=1e-10)
 assert math.isclose(2*e31*a1+e33*float(x['alpha3_for_p2_plus72_micro_per_K']),72,abs_tol=1e-10)
assert len(list(csv.DictReader((p/'zgonik_table_II_inputs.csv').open())))==11
print('PASS WP6c: 36 unique cases, residuals, nominal baselines, diagnostic identities and 11 input records')

# Audit all displayed table cells against the independently saved solve output.
import re
body=Path('wp6b_body.tex').read_text()
section=body.split('\\label{tab:piezo_sensitivity}',1)[1].split('\\end{table}',1)[0]
lines=re.findall(r'^\s*(-?\d+\.\d)\s*&\s*(\d+\.\d)\s*&\s*(-?\d+\.\d+)\s*&\s*(-?\d+\.\d+)\s*&\s*(-?\d+\.\d+)\s*&\s*(-?\d+\.\d+)',section,re.M)
assert len(lines)==9
for e31,e33,*values in lines:
 for value,(model,case) in zip(values,[('plane_strain','E'),('plane_strain','A'),('3D_W_h_40','E'),('3D_W_h_40','A')]):
  actual=next(float(x['voltage_V']) for x in r if x['model']==model and x['case']==case and float(x['e31_C_m2'])==float(e31) and float(x['e33_C_m2'])==float(e33))
  assert abs(float(value)-actual)<=0.0000051
print('PASS manuscript sensitivity table transcription')
