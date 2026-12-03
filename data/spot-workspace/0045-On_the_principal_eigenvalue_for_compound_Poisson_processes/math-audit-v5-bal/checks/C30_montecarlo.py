# D=(0,1), A=(-1.5,1.2) (non-symmetric), D-D=(-1,1) subset A, |A|=2.7>=2|D|
# Check A(x,n,D)=(|D|/|A|)^n for several x in D, and for comparison a D with D-D not in A.
import numpy as np
rng=np.random.default_rng(0); M=2_000_000
def Aest(x,n,lo,hi,a,b):
    pos=np.full(M,x); alive=np.ones(M,bool)
    for k in range(n):
        pos=pos+rng.uniform(a,b,M); alive&=(pos>lo)&(pos<hi)
    return alive.mean()
q=1/2.7
for x in [0.01,0.5,0.99]:
    for n in [1,2,4]:
        print(f"x={x} n={n} MC={Aest(x,n,0,1,-1.5,1.2):.5f} q^n={q**n:.5f}")
# D*=(-1/2,1/2), A*=(-1.35,1.35): D*-D*=(-1,1) subset A*
for n in [1,3]: print("sym n",n,Aest(0.3,n,-.5,.5,-1.35,1.35),q**n)
# counter-control: A=(-0.8,1.9), |A|=2.7 but D-D not subset A
print("control n=2 x=0.1",Aest(0.1,2,0,1,-0.8,1.9),q**2)
