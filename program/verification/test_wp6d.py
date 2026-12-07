"""WP6d saved-output consistency, mesh comparisons, and independent regression."""
import csv,math,re
from pathlib import Path
P=Path('results_wp6d')
def read(p):
 with open(p,newline='') as f:return list(csv.DictReader(f))
def near(a,b):assert math.isclose(float(a),float(b),rel_tol=1e-9,abs_tol=1e-12),(a,b)
r=read(P/'basis_solves.csv');c=read(P/'coefficients.csv');mesh=read(P/'mesh_sensitivity.csv');b=read(P/'brackets.csv')
assert len(r)==81 and len(c)==27 and len(mesh)==12 and len(b)==3
assert len({(q['model'],q['e31_C_m2'],q['width_h'],q['level'],q['load']) for q in r})==81
assert max(float(q['scaled_relative_residual']) for q in r if q['model']=='3D')<1e-8
for q in c:
 gr={x['load']:x for x in r if all(x[k]==q[k] for k in ['model','e31_C_m2','width_h','level'])}
 a=float(gr['basis_a']['V']);bb=float(gr['basis_b']['V']);v=float(gr['nominal']['V'])
 near(q['a_V_per_microK'],a);near(q['b_V_per_microK'],bb);near(q['nominal_direct_V'],v);near(q['zero_alpha3_over_alpha1'],-a/bb);near(q['zero_alpha3_micro_per_K'],-21.8*a/bb)
 assert abs(v-21.8*a+4.3*bb)<1e-10
old=read('results_wp6a/phase_solves.csv')
for q in r:
 if float(q['e31_C_m2']) != -.7:continue
 ref=next(x for x in old if x['model']==q['model'] and x['case']==q['load'] and (q['model']=='plane_strain' or (x['width_h']==q['width_h'] and x['level']==q['level'])))
 near(q['V'],ref['V'])
old=read('results_wp6c/piezo_sensitivity.csv')
for q in r:
 if q['load']!='nominal' or (q['model']=='3D' and (q['width_h']!='40' or q['level']!='2')):continue
 model='3D_W_h_40' if q['model']=='3D' else 'plane_strain'
 ref=next(x for x in old if x['model']==model and x['case']=='E' and float(x['e31_C_m2'])==float(q['e31_C_m2']) and float(x['e33_C_m2'])==6.7)
 near(q['V'],ref['voltage_V'])
for m in mesh:
 vals=[next(float(q['nominal_direct_V']) for q in c if q['model']=='3D' and q['e31_C_m2']==m['e31_C_m2'] and q['width_h']==m['width_h'] and q['level']==str(level)) for level in (1,2)]
 near(m['V_level1'],vals[0]);near(m['V_level2'],vals[1]);near(m['delta_V_level2_minus_level1'],vals[1]-vals[0])
 assert (m['near_zero_mesh_sensitive']=='True')==(abs(vals[1])<=5*abs(vals[1]-vals[0]) or vals[0]*vals[1]<=0)
for q in b:
 lo=next(x for x in c if x['model']=='3D' and x['e31_C_m2']==q['e31_C_m2'] and x['width_h']==q['bracket_low'] and x['level']=='2')
 hi=next(x for x in c if x['model']=='3D' and x['e31_C_m2']==q['e31_C_m2'] and x['width_h']==q['bracket_high'] and x['level']=='2')
 vl=float(lo['nominal_direct_V']);vh=float(hi['nominal_direct_V']);assert vl*vh<0
 near(q['interpolated_crossing_width_h'],float(q['bracket_low'])-vl*(float(q['bracket_high'])-float(q['bracket_low']))/(vh-vl))
print('PASS 81 independent solves, alpha linearity, mesh differences and sampled brackets')
print('PASS WP6a nominal basis and WP6c plane-strain / W-h=40 comparisons (1e-9 relative)')
# Validate manuscript table as printed.
s=Path('wp6b_body.tex').read_text().split('\\label{tab:e31phase}',1)[1].split('\\end{table}',1)[0]
lines=re.findall(r'^\s*(-?\d+\.\d)\s*&\s*(5|20|40|100|Plane strain)\s*&\s*\$?([+-]?\d+\.\d+)(?:\^\{\\dagger\})?\$?\s*&\s*\$?([+-]?\d+\.\d+)\$?',s,re.M)
assert len(lines)==15, len(lines)
for e,w,v,ratio in lines:
 q=next(q for q in c if float(q['e31_C_m2'])==float(e) and ((w=='Plane strain' and q['model']=='plane_strain') or (q['model']=='3D' and q['width_h']==w and q['level']=='2')))
 assert abs(float(v)-float(q['nominal_direct_V']))<=0.0000051
 assert abs(float(ratio)-float(q['zero_alpha3_over_alpha1']))<=0.0000051
print('PASS manuscript table transcription')
