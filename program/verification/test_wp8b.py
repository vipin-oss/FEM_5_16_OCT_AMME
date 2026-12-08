"""Verify WP8b tabulated values and manufactured-solution rates."""
import csv,re,math
from pathlib import Path
import tpfem as t
s=Path('wp6b_body.tex').read_text()
table=s.split('\\label{tab:wp8-material}',1)[1].split('\\end{table}',1)[0]
for text in ['222,108,111','151,61,134','34.2,-0.7,6.7','2200,56','21.8,-4.3',r'-3.41\times10^{-4}']:
 assert text in table,text
m=t.MAT
for key,expected in {'C11':222e9,'C12':108e9,'C13':111e9,'C33':151e9,'C44':61e9,'e15':34.2,'e31':-.7,'e33':6.7,'k11':2200*t.EPS0,'k33':56*t.EPS0,'a1':21.8e-6,'a3':-4.3e-6,'p3':-3.41e-4}.items():
 assert math.isclose(m[key],expected,rel_tol=1e-12),(key,m[key],expected)
r=list(csv.DictReader(open('program/verification/results_wp3/mms.csv')))
for order in ('1','2'):
 a=next(x for x in r if x['n']=='16' and x['potential_order']==order)
 b=next(x for x in r if x['n']=='32' and x['potential_order']==order)
 for field in ('u_L2','u_H1seminorm','phi_L2','phi_H1seminorm'):
  assert math.isclose(math.log(float(a[field])/float(b[field]))/math.log(2),float(b['rate_'+field]),rel_tol=1e-12)
assert 'the sign of $\\alpha_3$ at the reference temperature is not' in s
print('PASS material table against solver inputs and MMS observed-rate formula against CSV')
