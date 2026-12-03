# Theorem 1.4 (q=2) and Theorem 1.5 over kappa=Q, S={inf,2,3}, a1=0, a2=1, x=3^(2^k) (integers, hence simple).
# For integer x, integer a and prime p not in S: chi_p(x,a)=|x-a|_p (denominators are 1), so
# N(x,a)=sum_{p not in S} ord_p(x-a) log p = log of the S-free part of |x-a|.  N(x,inf)=0 (x is a p-unit/integral for p not in S).
from mpmath import mp, log, sqrt, mpf
mp.dps=50
def sfree(n,S=(2,3)):
    n=abs(n)
    for p in S:
        while n%p==0: n//=p
    return n
def v(n,p):
    c=0
    while n%p==0: n//=p; c+=1
    return c
for k in range(1,16):
    x=3**(2**k)
    h=log(sqrt(1+mpf(x)**2))
    N0=log(sfree(x)); N1=log(sfree(x-1)); Ninf=0
    print(k, "v2(x-1)=",v(x-1,2), " h-N(x,0)-N(x,1)-N(x,inf) =", mp.nstr(h-N0-N1-Ninf,12), " (k+2)log2 =", mp.nstr((k+2)*log(2),12))
