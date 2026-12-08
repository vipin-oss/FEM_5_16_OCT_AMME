"""Check joint sweeps, independent references, identities and quoted extrema."""
import csv, math
from pathlib import Path
import tpfem as t
import confinement as c
rd=lambda p:list(csv.DictReader(open(p,newline='')))
sets=[]
for key in ('e31','e33'):
 rows=rd(f'results_wp8/restraint_{key}_80x40.csv');sets.append(rows)
 assert len(rows)==18
 assert {(float(r['lambda']),float(r[key+'_C_m2'])) for r in rows}=={(l,e) for l in (0.,.2,.4,.6,.8,1.) for e in ((-1.3,-.7,-.1) if key=='e31' else (6.4,6.7,7.0))}
 for r in rows:
  assert (r['nx'],r['nz'])==('80','40') and float(r['V_A_V'])<0
  assert math.isclose((float(r['V_A_V'])-float(r['V_E_V']))/float(r['V_D_V']),float(r['screening_ratio']),rel_tol=1e-12)
  if float(r[key+'_C_m2'])==(-.7 if key=='e31' else 6.7):
   v=next(q for q in rd('results_wp7/lambda_sweep.csv') if float(q['lambda'])==float(r['lambda']))
   assert math.isclose(float(r['V_A_V']),float(v['V_A']),rel_tol=1e-9)
   assert math.isclose(float(r['V_E_V']),float(v['V_E']),rel_tol=1e-9,abs_tol=1e-12)
 assert Path(f'results_wp8/restraint_{key}_maps.pdf').is_file()
for r in sets[0]:
 if float(r['lambda'])==1:
  q=next(q for q in rd('results_wp6c/piezo_sensitivity.csv') if q['model']=='plane_strain' and float(q['e31_C_m2'])==float(r['e31_C_m2']) and float(q['e33_C_m2'])==6.7 and q['case']=='A')
  assert math.isclose(float(r['V_A_V']),float(q['voltage_V']),rel_tol=1e-9)
old=t.MAT['e31']
try:
 t.MAT['e31']=-1.3
 a=c.local_fe(80,40,'A','full',0.);e=c.local_fe(80,40,'E','full',0.)
 r=next(r for r in sets[0] if float(r['lambda'])==0 and float(r['e31_C_m2'])==-1.3)
 assert math.isclose(a,float(r['V_A_V']),rel_tol=1e-9)
 assert math.isclose(e,float(r['V_E_V']),rel_tol=1e-9)
finally:t.MAT['e31']=old
body=Path('wp6b_body.tex').read_text()
for value in ('0.3992','0.5373','0.3994','0.5147','0.4084','0.5135'):assert value in body
print('PASS joint grids, voltage identities, Case A signs, WP7/WP6c baselines and independently recomputed minimum')
