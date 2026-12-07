"""Local restraint analytical interior and user-provided Eklund transcription."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import tpfem as t
import confinement as c
out=Path('results_wp6a');out.mkdir(exist_ok=True)
root=brentq(lambda x:c.interior('E','full',x),0.,1.,xtol=1e-14)
assert abs(root-0.47356419149323253)<1e-8
with (out/'interior_lambda.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['lambda','case_E_interior_V','case_A_interior_V']);
 for lam in sorted(set(list(np.linspace(0,1,101))+[root])):w.writerow([lam,c.interior('E','full',lam),c.interior('A','full',lam)])
print('interior lambda crossing',root,'Case E endpoints',c.interior('E','full',0),c.interior('E','full',1),flush=True)
# SI Table S3 PDF verification reported by the user; this script does not retrieve the SI.
e31,e33=t.MAT['e31'],t.MAT['e33'];a1=t.MAT['a1'];a3=t.MAT['a3'];p1,p2=-341.,72.;derived=(p2-2*e31*a1*1e6)/e33
p2_measured=(2*e31*a1+e33*a3)*1e6
with (out/'secondary_diagnostic.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['quantity','value','unit','source']);w.writerows([
 ['p1',p1,'microC/m2/K','Eklund and Karttunen SI Table S3, verified from the SI PDF'],['p2',p2,'microC/m2/K','Eklund and Karttunen SI Table S3, verified from the SI PDF'],['total',p1+p2,'microC/m2/K','Eklund and Karttunen SI Table S3, verified from the SI PDF'],['e31',e31,'C/m2','program/verification/tpfem.py'],['e33',e33,'C/m2','program/verification/tpfem.py'],['alpha1',a1*1e6,'micro/K','program/verification/tpfem.py'],['alpha3_nominal',a3*1e6,'micro/K','program/verification/tpfem.py'],['nominal_p2_from_mixed_tensors',p2_measured,'microC/m2/K','2*e31*alpha1+e33*alpha3'],['alpha3_required_for_transcribed_p2',derived,'micro/K','(p2-2*e31*alpha1)/e33']])
print('secondary nominal',p2_measured,'required alpha3',derived,flush=True)
