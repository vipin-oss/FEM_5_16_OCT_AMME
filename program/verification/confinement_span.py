import csv
import confinement as c
import tpfem as t
from scipy.optimize import brentq
old=t.L
with open('confinement_span.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['L_over_h','nx','nz','lambda_FE','lambda_interior','delta'])
    for Lh,nx in [(10,48),(20,96),(40,192)]:
        t.L=Lh*t.H
        r=brentq(lambda l:c.local_fe(nx,24,'E','full',l),.4,.55,xtol=1e-9)
        ri=brentq(lambda l:c.interior('E','full',l),.4,.55)
        row=[Lh,nx,24,r,ri,r-ri];w.writerow(row);f.flush();print(row,flush=True)
t.L=old
