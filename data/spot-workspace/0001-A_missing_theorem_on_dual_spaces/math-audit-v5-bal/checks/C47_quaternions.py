# C47: H with C*-norm |q| has isometric complex Banach structure J q = i q:
# J^2=-I and s+tJ isometric when s^2+t^2=1; H is noncommutative so not a 2-dim complex C*-algebra (only C^2).
import numpy as np
def qmul(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0])
I=np.array([0,1.,0,0]); rng=np.random.default_rng(1); err=0
for _ in range(10000):
    q=rng.normal(size=4); th=rng.uniform(0,6.3); s,t=np.cos(th),np.sin(th)
    err=max(err,abs(np.linalg.norm(s*q+t*qmul(I,q))-np.linalg.norm(q)), np.linalg.norm(qmul(I,qmul(I,q))+q))
    # C*-identity |q*q| = |q|^2
print("max isometry/J^2 residual:",err)
j=np.array([0,0,1.,0]); print("ij - ji =",qmul(I,j)-qmul(j,I),"(nonzero => noncommutative)")
