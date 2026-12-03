# Cross-check (routes to C13/C01): limit of P_x(S_{n+1} in D | S_1..S_n in D) is the spectral radius rho of
# K f(x)=int_D j(y-x) f(y) dy on L^2(D), not alpha=<1,K1>/|D|. D=(0,1), j=uniform(-h,h).
import numpy as np
h=0.1; M=2000; xs=(np.arange(M)+0.5)/M
K=(np.abs(xs[:,None]-xs[None,:])<h)/(2*h)/M
alpha=K.sum()/M
rho=np.linalg.eigvalsh(K).max()
# direct: survival chain ratio
v=np.ones(M); 
for n in range(400): w=K@v; ratio=w.sum()/v.sum(); v=w/np.linalg.norm(w)
print('alpha=',alpha,' rho=',rho,' limiting survival ratio=',ratio)
