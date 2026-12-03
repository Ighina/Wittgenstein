import mpmath as mp
mp.mp.dps=40
worst=None
for n in [2,3,4,8,16,100,10**6]:
    for k in range(1,40):
        lhs=mp.e**(-(mp.mpf(50)/8)*mp.mpf(n)**(mp.mpf(1)/k)*mp.log(n)); rhs=1/(2*mp.mpf(n)**3)
        assert lhs<=rhs,(n,k)
        r=lhs/rhs; worst=r if worst is None or r>worst else worst
print("exp(-(50/8)n^{1/k} ln n) <= 1/(2n^3) holds on grid; max ratio",worst)
# E[X_{k-1}] >= t/2 requires t <= n-ish; check n=4096,k=2
import math
n,k=4096,2; t=math.ceil(100*n**0.5*math.log(n)); EX=n*(1-(1-1/n)**t)
print("n=4096,k=2: t=",t," E[X_{k-1}]=",EX," t/2=",t/2," E>=t/2?",EX>=t/2)
