"""Inventory all archived screening ratios and compatible A/E response pairs.

Scans results_wp7 and results_wp8 CSVs with screening/primary response fields,
results_wp6c/piezo_sensitivity.csv and archived 3D width response files.
A/E pairing is restricted to the fixed nominal p3 and k33 data in the WP6c
sensitivity and historical width datasets. Incomplete A/E groups are ignored,
never reconstructed from E alone. The input file/row and case identify extrema.
"""
import csv,glob,json,math,sys,io
from collections import defaultdict
from pathlib import Path
import tpfem as t
ROOT=Path('.')
files=sorted(set(glob.glob('results_wp7/*.csv')+glob.glob('results_wp8/*.csv')+
                 ['results_wp6c/piezo_sensitivity.csv']+
                 glob.glob('results_width_refinement/width_*.csv')+
                 glob.glob('results_width_refinement/prior_remote_*.csv')+
                 glob.glob('program/verification/results_wp2/width_3d*.csv')))
vd=t.MAT['p3']*t.DT*t.H/(2*t.MAT['k33']);values=[];scanned=[]
def add(value,source,row,kind,desc):
 x=float(value)
 if not math.isfinite(x):raise ValueError((source,row,kind,x))
 values.append({'value':x,'source':source,'row':row,'kind':kind,'case':desc})
def descriptor(r):
 skip={'screening_ratio','ratio_interior','interior_formula_ratio','V','V_A','V_E','V_D','V_A_V','V_E_V','V_D_V','V_E_secondary','V_A_minus_V_E','scaled_relative_residual','ndof','V_E_over_V_A','case','voltage_V'}
 return json.dumps({k:v for k,v in r.items() if k not in skip and v not in ('',None)},sort_keys=True,separators=(',',':'))
for path in files:
 if path.endswith('/screening_range.csv'):continue
 try:
  with open(path,newline='') as f:rows=list(csv.DictReader(f))
 except (UnicodeError,csv.Error):continue
 if not rows:continue
 fields=set(rows[0]);found=False
 for idx,r in enumerate(rows,2):
  av=r.get('V_A_V',r.get('V_A'));ev=r.get('V_E_V',r.get('V_E',r.get('V_E_secondary')));dv=r.get('V_D_V',r.get('V_D'))
  if av not in ('',None) and float(av)>=0:raise ValueError(f'STOP: Case A nonnegative in {path}:{idx}')
  if av not in ('',None) and ev not in ('',None) and r.get('V_A_minus_V_E') not in ('',None):
   if not math.isclose(float(av)-float(ev),float(r['V_A_minus_V_E']),rel_tol=1e-10,abs_tol=1e-12):raise ValueError(f'STOP: decomposition mismatch {path}:{idx}')
  for key in ('screening_ratio','ratio_interior','interior_formula_ratio'):
   if r.get(key) not in ('',None):
    add(r[key],path,idx,key,descriptor(r));found=True
    if key=='screening_ratio' and av not in ('',None) and ev not in ('',None):
     # WP7 sweeps without an explicit V_D hold p3 and k33 nominal.
     effective_d=dv if dv not in ('',None) else (vd if path in ('results_wp7/piezo_screening.csv','results_wp7/lambda_sweep.csv','results_wp7/span_sweep.csv') else None)
     if effective_d is not None and not math.isclose((float(av)-float(ev))/float(effective_d),float(r[key]),rel_tol=1e-9,abs_tol=1e-12):raise ValueError(f'STOP: screening identity mismatch {path}:{idx}')
  if 'V_A' in fields and 'V_E' in fields and 'V_D' in fields and 'screening_ratio' not in fields:
   add((float(av)-float(ev))/float(dv),path,idx,'derived_V_A_V_E_V_D',descriptor(r));found=True
 if path=='results_wp6c/piezo_sensitivity.csv' or path.startswith('results_width_refinement/') or path.startswith('program/verification/results_wp2/width_3d'):
  if 'case' in fields and ('V' in fields or 'voltage_V' in fields):
   groups=defaultdict(dict)
   for idx,r in enumerate(rows,2):
    if r.get('case') not in ('A','E'):continue
    if r['case']=='A' and float(r.get('V',r.get('voltage_V')))>=0:raise ValueError(f'STOP: Case A nonnegative {path}:{idx}')
    key=descriptor(r);groups[key][r['case']]=(float(r.get('V',r.get('voltage_V'))),idx)
   for key,g in groups.items():
    if set(g)=={'A','E'}:
     add((g['A'][0]-g['E'][0])/vd,path,f"{g['A'][1]}/{g['E'][1]}",'paired_A_E_nominal_V_D',key);found=True
 if found:scanned.append(path)
if not values:raise RuntimeError('No screening ratios found')
i=csv.DictReader(open('results_wp7/interior_formula_check.csv'));r=next(i)
if not math.isclose(float(r['screening_formula']),float(r['ratio_interior']),rel_tol=1e-11):raise ValueError('STOP: interior formula mismatch')
lo=min(values,key=lambda x:x['value']);hi=max(values,key=lambda x:x['value'])
out=Path('results_wp8/screening_range.csv')
f=io.StringIO(newline='');w=csv.writer(f,lineterminator='\n')
w.writerow(['extremum','value','source','row','kind','case'])
for name,r in [('min',lo),('max',hi)]:w.writerow([name,r['value'],r['source'],r['row'],r['kind'],r['case']])
text=f.getvalue()
if '--check' in sys.argv:
 if not out.is_file() or out.read_text()!=text:raise AssertionError('screening_range.csv is stale; rerun screening_range.py')
else:out.write_text(text)
print(f'PASS {len(values)} screening records from {len(scanned)} CSVs')
for name,r in [('minimum',lo),('maximum',hi)]:print(name,r)
