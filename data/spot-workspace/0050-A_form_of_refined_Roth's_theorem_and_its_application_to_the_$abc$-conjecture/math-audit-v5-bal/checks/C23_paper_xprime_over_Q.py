# kappa=Q (class number 1, so K=Q works in [3] Thm 2.32), S={inf}, q=2, a1=0,a2=1, x=3^(2^k).
# Paper's construction (l.395-409, Remark l.411-471): a0 = prod p^(r-1) over zeros of x and x-1,
# a_inf = prod Q^(u+1) over poles (none: x integer) -> x0 = generator of a0, x_inf = 1, x' = x0.
# Check: (a) truncation N + sum N - N_{x'} == Nbar-sum ; (b) (19) gap ; (c) (18) gap S_{x'} - 2m(x'Q).
from sympy import factorint, Integer
import mpmath as mp
mp.mp.dps = 80
L = lambda n: mp.log(mp.mpf(n))
lp = lambda y: max(mp.mpf(0), mp.log(abs(mp.mpf(y))))     # log^+ ; m(y,inf)=log^+|y|+O(1)
for k in range(1, 6):
    x = Integer(3)**(2**k)
    fx, fx1 = factorint(x), factorint(x-1)
    rad1 = 1
    for p in fx1: rad1 *= p
    a0 = 1
    for f in (fx, fx1):
        for p, r in f.items(): a0 *= p**(r-1)
    xp = Integer(a0)
    N_inf, N0, N1 = 0, L(x), L(x-1)
    Nb = L(3) + L(rad1)
    Nxp = 2*N_inf - 0 + L(xp)          # N(x',inf)=0, N(x',0)=log x0
    trunc = (N_inf + N0 + N1 - Nxp) - Nb
    m_xQ = lp(xp/(x*(x-1)))
    S = (lp(xp/x) + lp(xp/(x-1)))/2 + m_xQ
    gap19 = L(x) - (Nb + 2*m_xQ)
    print(f"k={k}: truncation residual={mp.nstr(trunc,5)}  (19) LHS-RHS={mp.nstr(gap19,8)}  "
          f"(18) S_x'-2m(x'Q)={mp.nstr(S-2*m_xQ,8)}  log x={mp.nstr(L(x),6)}")
