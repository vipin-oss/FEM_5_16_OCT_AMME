"""Case A/D/E plane-strain energy terms per unit width and discrete balances."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import tpfem as t

OUT=Path('results_wp8'); OUT.mkdir(exist_ok=True)
def calculate(nx=80,nz=40,case='A'):
    r=t.solve_bfs(nx,nz,pyro=case!='E',piezo=case!='D')
    q,K,f=r['q'],r['K'],r['f']; mechanical=np.arange(len(q))%9!=8
    u=q*mechanical; phi=q*(~mechanical)
    elastic=.5*(u@(K@u)); dielectric=-.5*(phi@(K@phi))
    coupling=u@(K@phi); thermal=u@f; primary=-(phi@f)
    m=t.MAT; alpha=np.array([m['a1'],m['a1'],m['a3']]); C=np.array([[m['C11'],m['C12'],m['C13']],[m['C12'],m['C11'],m['C13']],[m['C13'],m['C13'],m['C33']]])
    constant=.5*(alpha@C@alpha)*t.L*t.H*t.DT**2/3
    top=np.arange(nz,(nx+1)*(nz+1)*(1),nz+1)*9+8
    residual=K@q-f; charge=residual[top].sum()
    return dict(case=case,nx=nx,nz=nz,V_V=r['V'],elastic_quadratic_J_per_m=elastic,dielectric_J_per_m=dielectric,coupling_J_per_m=coupling,thermal_work_J_per_m=thermal,primary_work_J_per_m=primary,thermal_constant_J_per_m=constant,elastic_mismatch_J_per_m=elastic-thermal+constant,mechanical_balance_J_per_m=2*elastic+coupling-thermal,electric_balance_J_per_m=coupling-2*dielectric+primary,top_charge_C_per_m=charge)

def main():
    rows=[calculate(case=c) for c in ('A','D','E')]
    if rows[0]['V_V']>=0: raise ValueError('STOP: Case A changed sign')
    with (OUT/'energy_partition.csv').open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n");wr.writeheader();wr.writerows(rows)
    # Read the archive back so that the figure is generated from recorded values.
    with (OUT/'energy_partition.csv').open(newline='') as f:
        rows=[{k: (v if k=='case' else float(v)) for k,v in row.items()} for row in csv.DictReader(f)]
    # Plot only the positive elastic mismatch and dielectric terms; other signed
    # enthalpy terms and balance residuals are retained in the CSV.
    fig,ax=plt.subplots(figsize=(5,3.2),constrained_layout=True)
    x=np.arange(len(rows));ax.bar(x-.18,[r['elastic_mismatch_J_per_m'] for r in rows],.36,label='Elastic mismatch')
    ax.bar(x+.18,[r['dielectric_J_per_m'] for r in rows],.36,label='Dielectric field')
    ax.set_xticks(x,('A','D','E'));ax.set_ylabel('Energy per unit width (J/m)');ax.legend(frameon=False)
    fig.savefig(OUT/'energy_partition.pdf');print(rows)
if __name__=='__main__': main()
