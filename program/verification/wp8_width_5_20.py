"""Recompute 3D Hex8 width cases on the archived two uniform mesh levels."""
import csv
from pathlib import Path
import tpfem as t
import width3d as w
OUT=Path('results_wp8/width_5_20.csv');vd=t.MAT['p3']*t.DT*t.H/(2*t.MAT['k33'])
def main():
 rows=[]
 for width in (5,20):
  for level in (1,2):
   nx,ny,nz=20*level,width*level,2*level
   a,na,ra=w.solve(nx,ny,nz,width,'A','full')
   if a>=0:raise RuntimeError('STOP: Case A nonnegative')
   e,ne,re=w.solve(nx,ny,nz,width,'E','full')
   assert na==ne
   rows.append((width,level,nx,ny,nz,na,a,e,vd,(a-e)/vd,ra,re))
   print(rows[-1],flush=True)
 with OUT.open('w',newline='') as f:
  writer=csv.writer(f,lineterminator='\n');writer.writerow(['width_h','level','nx','ny','nz','ndof','V_A_V','V_E_V','V_D_V','screening_ratio','residual_A','residual_E']);writer.writerows(rows)
if __name__=='__main__':main()
