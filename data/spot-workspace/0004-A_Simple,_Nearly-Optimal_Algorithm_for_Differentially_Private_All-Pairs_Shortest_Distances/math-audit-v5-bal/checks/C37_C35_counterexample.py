import math
from fractions import Fraction
def t_of(n,k,logf=math.log): return math.ceil(100*n**(1/k)*logf(n))
print("n k i |A^r_i| t  |A^r_i|*t  n   (t/4)n^{1-(i+1)/k}  bound>n?")
for n,k in [(4096,3),(4096,4),(4096,6),(4096,12),(2**20,2),(2**20,4),(2**20,20),(10**6,3),(2**30,3),(2**30,30)]:
    assert 2<=k<=math.floor(math.log(n)/math.log(2))
    for i in range(1,k):
        A=n**(1-(i+1)/k); t=t_of(n,k)
        lb=(t/4)*A
        if i==1 or i==k-1:
            print(n,k,i,round(A,3),t,round(A*t),n,round(lb),"YES" if lb>n else "no", "  C37 holds" if A*t<=n else "  C37 FAILS")
# For every n>=8, k=floor(log2 n), i=1 : lower bound exceeds n
cnt=0
for n in range(8,200001):
    k=int(math.floor(math.log(n)/math.log(2)))
    A=n**(1-2/k); t=t_of(n,k)
    if (t/4)*A<=n: cnt+=1
print("n in [8,2e5] with k=floor(log2 n), i=1 where (t/4)n^{1-2/k} <= n:",cnt)
