# Theorem 2.1 (14) with ONE fixed x' (literal quantifier order), kappa=Q, S={inf}, q=2, a1=0, a2=1.
# For integer x: Nbar(x,inf)=0, Nbar(x,0)=log rad(x), Nbar(x,1)=log rad(x-1),
# m(x'Q(x),inf)=log sqrt(1+|x'/(x(x-1))|^2) -> 0 for any fixed x' (any K: all arch. w give same |.|).
# (14) would need  h(x) - [log rad x + log rad(x-1) + 2 m] bounded above. Take x = 3^(2^k).
from sympy import factorint, Integer
import mpmath as mp
mp.mp.dps = 60
for xp in [Integer(1), Integer(10)**6]:
    print("x' =", xp)
    for k in range(1, 9):
        x = Integer(3)**(2**k)
        v2 = factorint(x-1, limit=10**6) if k <= 5 else None
        # exact 2-adic valuation of x-1
        n, e = x-1, 0
        while n % 2 == 0: n //= 2; e += 1
        if k <= 5:
            rad = 1
            for p in factorint(x-1): rad *= p
            radbound = rad
        else:
            radbound = 2*n          # rad(x-1) <= 2 * oddpart(x-1)
        h = mp.log(mp.sqrt(1+mp.mpf(x)**2))
        m = mp.log(mp.sqrt(1+(mp.mpf(xp)/(mp.mpf(x)*(x-1)))**2))
        gap = h - (mp.log(3) + mp.log(radbound) + 2*m)
        print(f"k={k} v2(x-1)={e} (k+2={k+2})  LHS-RHS >= {mp.nstr(gap,8)}   ((k+1)log2-log3={mp.nstr((k+1)*mp.log(2)-mp.log(3),8)})")
