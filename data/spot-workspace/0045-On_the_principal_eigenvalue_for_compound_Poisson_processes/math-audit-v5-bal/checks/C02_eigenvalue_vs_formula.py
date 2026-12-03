# Killed compound Poisson on D=(-1/2,1/2) (d=1), jump pdf j Gaussian N(0,s^2) (radial, strictly decreasing, D=D*, j=j*).
# Generator on L^2(D): L f = r(Kf - f), Kf(x)=int_D j(y-x) f(y) dy.  lambda_1 = r(1-kappa_1), kappa_1 = top eig of K.
# Theorem 2.1 / (2.1) claim lambda_1 = r(1-alpha), alpha = <K1,1>/|D|.
import numpy as np
from scipy.linalg import expm
r=1.0
for s in [0.1,0.25,0.5,1.0]:
    n=400
    x,w=np.polynomial.legendre.leggauss(n); x=x/2; w=w/2
    j=lambda u: np.exp(-u**2/(2*s*s))/np.sqrt(2*np.pi)/s
    K=np.sqrt(w)[:,None]*j(x[None,:]-x[:,None])*np.sqrt(w)[None,:]
    kap=np.linalg.eigvalsh(K)[-1]
    alpha=(w@j(x[None,:]-x[:,None])@w)/1.0
    lam_true=r*(1-kap); lam_paper=r*(1-alpha)
    # direct decay rate of Q(t)=int_D P_x(tau>t)dx = sqrt(w)^T exp(-rt(I-K)) sqrt(w)
    sw=np.sqrt(w); M=-r*(np.eye(n)-K)
    t1,t2=40.0,80.0
    Q1=sw@expm(M*t1)@sw; Q2=sw@expm(M*t2)@sw
    rate=-(np.log(Q2)-np.log(Q1))/(t2-t1)
    print(f"s={s}: kappa1={kap:.6f} alpha={alpha:.6f} lambda_true={lam_true:.6f} decay(Q)={rate:.6f} paper r(1-alpha)={lam_paper:.6f}")
