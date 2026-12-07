"""Diagnostic local secants and derivative of quadratic fits at 300 K.
No independent coefficients substituted. Assumes independent reported lattice SU
only for secant propagation; OLS errors conditional on polynomial model."""
import csv,numpy as np
a=np.genfromtxt('lattice_source.csv',delimiter=',',names=True)
T=a['T_K'];Y=np.array([a['a_A'],a['c_A']]).T
SU=np.array([a['a_SU_A'],a['c_SU_A']]).T
with open('local_alpha_diagnostic.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['method','Tmin','Tmax','n','alpha1_micro','alpha3_micro','se1','se3','cov13'])
    for i in range(len(T)-1):
        den=Y[i:i+2].mean(axis=0);dt=T[i+1]-T[i]
        slope=(Y[i+1]-Y[i])/dt
        # delta method includes uncertainty of denominator
        g0=-Y[i+1]/(dt*den**2);g1=Y[i]/(dt*den**2)
        se=1e6*np.sqrt((g0*SU[i])**2+(g1*SU[i+1])**2)
        row=['secant',T[i],T[i+1],2,*(1e6*slope/den),*se,''];w.writerow(row);print(row)
    for n in range(4,9):
        x=T[:n]-300;X=np.column_stack([np.ones(n),x,x*x]);y=Y[:n]
        b=np.linalg.lstsq(X,y,rcond=None)[0];r=y-X@b
        # fixed fitted intercept normalization; derivative at 300K
        scale=np.diag(1e6/b[0]);cov=scale@(r.T@r/(n-3)*np.linalg.inv(X.T@X)[1,1])@scale
        row=['quadratic derivative at 300 K',T[0],T[n-1],n,*(scale@b[1]),*np.sqrt(np.diag(cov)),cov[0,1]];w.writerow(row);print(row)
