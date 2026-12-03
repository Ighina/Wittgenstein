# C23: Monte Carlo check of int_D A(x,n,D)dx = int_{TD} Atilde(y,n,TD)dy with Jtilde=T J, |det T|=1 (2D shear); also the wrong reading Jtilde=T^{-1}J
import numpy as np
rng=np.random.default_rng(0)
T=np.array([[1.0,1.5],[0.0,1.0]]); Ti=np.linalg.inv(T)
inD=lambda p:(np.abs(p[...,0])<1)&(np.abs(p[...,1])<0.5)   # D rectangle area 2
def inTD(p): return inD(p@Ti.T)
def inTiD(p): return inD(p@T.T)
M=1_000_000
def est(inS, area_box, box, jump, n, reps=20):
    tot=0
    for r in range(reps):
        x=rng.uniform(-box,box,(M,2)); ok=inS(x); s=x.copy()
        for k in range(n):
            s=s+jump(M); ok&=inS(s)
        tot+=ok.mean()
    return tot/reps*area_box
J=lambda m: rng.uniform([-1,-0.3],[1.2,0.7],(m,2))   # A non-symmetric box
for n in (1,2):
  for rep in range(1):
    print(n,"orig",round(est(inD,36,3,J,n),3),"T-reading",round(est(inTD,36,3,lambda m:J(m)@T.T,n),3),
          "T^-1 reading on TD",round(est(inTD,36,3,lambda m:J(m)@Ti.T,n),3))
