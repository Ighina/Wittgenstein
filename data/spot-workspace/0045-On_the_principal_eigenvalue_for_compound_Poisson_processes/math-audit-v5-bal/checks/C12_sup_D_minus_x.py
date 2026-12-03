"""Check l. 211-214 of Lemma 4.4's proof for x outside D.

J ~ N(0,1), d=1, sigma=1, so j_n = gamma exactly and j_n(v/sqrt n) = gamma(v/sqrt n).
D = (0,1), x = 5, xi = 0.  LHS = |int_{D-x} gamma(v/sqrt n) dv - |D| gamma(0)|,
claimed bound (l. 214) = |D| sup_{v in D-D} |gamma(v/sqrt n) - gamma(0)|.
"""
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm

g = norm.pdf
for x in [0.5, 5.0]:
    for n in [1, 10, 100, 10000]:
        s = np.sqrt(n)
        lhs = abs(quad(lambda v: g(v / s), -x, 1 - x)[0] - g(0))
        rhs_Dx = max(abs(g(v / s) - g(0)) for v in np.linspace(-x, 1 - x, 2001))
        rhs_DD = g(0) - g(1 / s)  # sup over D-D=(-1,1)
        print(f"x={x} n={n}: LHS={lhs:.3e}  sup_(D-x)={rhs_Dx:.3e}  "
              f"sup_(D-D)={rhs_DD:.3e}  l.214 holds? {lhs <= rhs_DD + 1e-15}")
