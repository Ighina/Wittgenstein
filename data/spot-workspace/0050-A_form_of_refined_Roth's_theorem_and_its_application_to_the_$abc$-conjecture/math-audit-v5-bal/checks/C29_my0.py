# Instance of C06 counterexample: kappa=K=Q (class number 1), S={inf,2,3}, a=(0,1), x=3^(2^k).
# Remark construction: a_0 = prod_{p not in S, p^r || x(x-1)} p^(r-1), x_0=a_0; x integral => a_inf=(1), x_inf=1.
# y = 1/(x' Q(x)) = x(x-1)/x_0. m(y,0) >= sum_{w in {2,3}} log^+ 1/||y||_w.
from sympy import factorint, log, N
for k in range(1,7):
    x=3**(2**k); P=x*(x-1)
    f=factorint(x-1)
    a0=1
    for p,r in f.items():
        if p not in (2,3): a0*=p**(r-1)
    y=P//a0; assert P%a0==0
    fy=factorint(y)
    m=sum(fy.get(p,0)*log(p) for p in (2,3))
    print(k, "y integral:", True, " ord2(y)=",fy.get(2,0)," ord3(y)=",fy.get(3,0)," m(y,0)>=",N(m,10))
