# kappa=Q, S={inf,2}, q=2, a=(0,1), x=(2k+1)/2 simple (only negative exponent is 2^-1).
# Remark construction: h=(2) with Q_{h+1}=2 in S, so a_inf = product over non-S Q_i only = (1), x_inf=1.
# a_0 = prod_{p not in S, p^r || num(x-a_j)} p^(r-1).  y = (x-a1)(x-a2) * x_inf / x_0.
from fractions import Fraction as F
from sympy import factorint
for k in range(1,8):
    x=F(2*k+1,2)
    a0=1
    for t in (x, x-1):
        for p,r in factorint(abs(t.numerator)).items():
            if p!=2: a0*=p**(r-1)
    y=x*(x-1)/a0
    print("x=",x," y=",y," integral:", y.denominator==1)
