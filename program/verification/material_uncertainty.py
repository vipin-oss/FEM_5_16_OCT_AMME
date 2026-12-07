"""WP4: Nakatani et al. Table 1, p153, tetragonal rows, paired regression.
Original table verified in supplied PDF (DOI 10.1107/S2052520615022544).
OLS residual covariance estimates joint slope uncertainty conditional on fixed
temperature and fixed normalization means; no independent-error instrument model.
"""
import csv, numpy as np
from scipy.stats import f
import tpfem as t
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
T=np.array([298,303,323,343,363,378,388,398.])
Y=np.array([[3.9925,4.0373],[3.9925,4.0371],[3.9946,4.0375],[3.9962,4.0363],[3.9981,4.0342],[3.9996,4.0328],[4.0008,4.0309],[4.0020,4.0280]])
SU=np.array([[.0002,.0003],[.0002,.0002],[.0001,.0002],[.0002,.0003],[.0001,.0002],[.0003,.0005],[.0001,.0002],[.0001,.0002]])
def fit(n):
    x=T[:n]-T[:n].mean();y=Y[:n];X=np.column_stack([np.ones(n),x])
    b=np.linalg.lstsq(X,y,rcond=None)[0];r=y-X@b
    norm=np.diag(1e6/y.mean(axis=0))
    cov=norm@(r.T@r/(n-2)/(x@x))@norm
    return norm@b[1],cov
def voltage(a,b):
    m=dict(t.MAT,a1=a*1e-6,a3=b*1e-6)
    return t.solve_bfs(48,24,mat=m,pyro=False)['V']
coef=np.array([voltage(1,0),voltage(0,1)])
def secondary(a):
    return 2*t.MAT['e31']*a[0]+t.MAT['e33']*a[1] # micro C/m2K
with open('lattice_source.csv','w',newline='') as out:
    w=csv.writer(out);w.writerow(['T_K','a_A','c_A','a_SU_A','c_SU_A']);w.writerows(np.column_stack([T,Y,SU]))
with open('material_windows.csv','w',newline='') as out:
    w=csv.writer(out);w.writerow(['n','Tmax','alpha1_micro','alpha3_micro','se1','se3','cov13','correlation','V_E','p2_micro'])
    for n in range(3,9):
        a,cov=fit(n);se=np.sqrt(np.diag(cov))
        v=voltage(*a);row=[n,T[n-1],*a,*se,cov[0,1],cov[0,1]/np.prod(se),v,secondary(a)]
        w.writerow(row);print(row)
a,cov=fit(4)
# Conditional joint 95% ellipse via multivariate normal regression slope.
# (b-b0)' S^-1 (b-b0) ~ p*nu/(nu-p+1)*F(p,nu-p+1), p=2, nu=n-2.
nu=2;dim=2;scale=dim*nu/(nu-dim+1)*f.ppf(.95,dim,nu-dim+1)
angs=np.linspace(0,2*np.pi,721);d,U=np.linalg.eigh(cov)
ellipse=a[:,None]+U@np.diag(np.sqrt(d*scale))@np.array([np.cos(angs),np.sin(angs)])
one=a[:,None]+U@np.diag(np.sqrt(d))@np.array([np.cos(angs),np.sin(angs)])
print('covariance',cov,'joint ellipse scale',scale,'voltage min/max',min(coef@ellipse),max(coef@ellipse))
print('nominal rounded mixed secondary',secondary(np.array([21.8,-4.3])))
with open('material_uncertainty.csv','w',newline='') as out:
    w=csv.writer(out);w.writerow(['alpha1','alpha3','V_E','region'])
    for tag,xy in [('joint95_conditional',ellipse),('unit_mahalanobis',one)]:
        for a1,a3 in xy.T:w.writerow([a1,a3,coef@np.array([a1,a3]),tag])
fig,ax=plt.subplots(figsize=(6.5,5),layout='constrained')
ax.plot(*ellipse,color='0.4',label='95% joint (conditional OLS)')
ax.plot(*one,color='#0072B2',label='Unit Mahalanobis contour')
ax.plot(*a,'o',label='Four-point fit')
for n in range(3,9):
    x,_=fit(n);ax.plot(*x,'x',color='#D55E00');ax.annotate(str(n),x,xytext=(4,4),textcoords='offset points')
lim=ax.get_xlim();xx=np.array(lim);ax.plot(xx,-coef[0]/coef[1]*xx,'--',label='Plane-strain V_E=0')
ax.set(xlim=lim,xlabel='alpha1 (1e-6/K)',ylabel='alpha3 (1e-6/K)',title='Joint regression uncertainty and window sensitivity')
ax.legend(fontsize=8);ax.grid(alpha=.2);fig.savefig('Fig12_material_uncertainty.pdf')

