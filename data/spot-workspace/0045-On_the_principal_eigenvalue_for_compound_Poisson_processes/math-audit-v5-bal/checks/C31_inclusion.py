# C31: D-D subset A, y in D  =>  |(D-y) cap A| = |D|; and hence A(x,n,D)=(|D|/|A|)^n (Monte Carlo), d=1
import numpy as np
rng=np.random.default_rng(1)
D=[(0,1),(1.5,2.0)]; lenD=1.5
A=(-2.2,2.5); lenA=4.7          # D-D = (-2,2) subset A
inD=lambda s: ((s>0)&(s<1))|((s>1.5)&(s<2))
grid=np.linspace(-3,3,600001); h=grid[1]-grid[0]
for y in (0.01,0.5,0.99,1.6,1.99):
    z=grid; m=np.sum(inD(z+y)&(z>A[0])&(z<A[1]))*h
    print("y",y,"|(D-y)capA|=",round(m,4),"|D|=",lenD)
M=4_000_000
for x0 in (0.3,1.8):
    s=np.full(M,x0); ok=np.ones(M,bool)
    for n in range(1,5):
        s=s+rng.uniform(*A,M); ok&=inD(s)
        print("x",x0,"n",n,"MC",round(ok.mean(),4),"(|D|/|A|)^n",round((lenD/lenA)**n,4))
