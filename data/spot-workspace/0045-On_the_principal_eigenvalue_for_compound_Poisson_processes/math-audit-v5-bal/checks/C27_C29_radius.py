# C27/C29: alpha=beta=rho_D, gamma=rho_A, |X|=w_d rho^d.  Exact (sympy Rational) comparison, incl. boundary |A|=2^d|D|.
import random, sympy as sp
bad=0; n=0
for _ in range(3000):
    d=random.randint(1,6)
    D=sp.Rational(random.randint(1,500),random.randint(1,50))
    A=random.choice([sp.Rational(random.randint(1,5000),random.randint(1,50)), 2**d*D])
    w=sp.pi**sp.Rational(d,2)/sp.gamma(1+sp.Rational(d,2))
    rD=(D/w)**sp.Rational(1,d); rA=(A/w)**sp.Rational(1,d)
    tri = bool(sp.simplify(rA-0)>0) and bool(sp.simplify(2*rD-rA)>0)
    big = bool(sp.simplify(rA-2*rD)>=0)
    if tri!=(A<2**d*D) or big!=(A>=2**d*D): bad+=1
    n+=1
print("cases",n,"mismatches:",bad)
