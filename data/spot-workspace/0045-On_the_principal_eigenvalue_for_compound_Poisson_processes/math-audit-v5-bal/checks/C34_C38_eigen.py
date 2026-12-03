# d=1 Nystrom discretisation of killed generator L f = r( K f - f ), K f(x)=(1/|A|) int_D 1_A(y-x) f(y) dy.
# lambda_1 = r(1 - kappa_max(K)).  r=1.
import numpy as np
def lam1(intervals,a,b,h=1e-3):
    xs=np.concatenate([np.arange(lo+h/2,hi,h) for lo,hi in intervals])
    diff=xs[None,:]-xs[:,None]
    K=((diff>a)&(diff<b)).astype(float)*h/(b-a)
    return 1-np.max(np.real(np.linalg.eigvals(K)))
# |A|>=2|D|: A=(-1.5,1.5), |D|=1
print("big A: interval", lam1([(0,1)],-1.5,1.5), " two pieces diam 1.4", lam1([(0,.5),(.9,1.4)],-1.5,1.5),
      " theory", 1-1/3)
print("big A, D-D not in A (pieces diam 2)", lam1([(0,.5),(1.5,2.0)],-1.5,1.5))
# |A|<2|D|: A=(-0.6,0.6), |D|=1
print("small A: interval", lam1([(0,1)],-.6,.6), " two pieces", lam1([(0,.5),(.7,1.2)],-.6,.6))
# small A non-centred (A=gamma E requires centred): A=(-0.2,1.0)
print("small A shifted:", lam1([(0,1)],-.2,1.0), " vs centred", lam1([(0,1)],-.6,.6))
