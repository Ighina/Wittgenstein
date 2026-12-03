# C15: phi = lam x^(d2-d1) q1(x)q1(-x)/(q2(x)q2(-x)) with q_i(0) != 0, fraction reduced  => deg phi = 2 max(d1,d2)
import random, sympy as sp
x = sp.symbols('x'); random.seed(1); bad = 0; tested = 0
for _ in range(300):
    d1, d2 = random.randint(0, 4), random.randint(0, 4)
    if max(d1, d2) == 0: continue
    q1 = sp.Poly([random.randint(1, 5)] + [random.randint(-5, 5) for _ in range(d1 - 1)] + [random.randint(1, 5)] if d1 else [random.randint(1,5)], x).as_expr()
    q2 = sp.Poly([random.randint(1, 5)] + [random.randint(-5, 5) for _ in range(d2 - 1)] + [random.randint(1, 5)] if d2 else [random.randint(1,5)], x).as_expr()
    N = sp.expand(q1*q1.subs(x, -x)); D = sp.expand(q2*q2.subs(x, -x))
    if sp.degree(sp.gcd(N, D), x) > 0: continue   # paper's reduced-fraction setting
    f = sp.cancel(x**(d2 - d1)*N/D); nu, de = sp.fraction(f)
    deg = max(sp.degree(nu, x), sp.degree(de, x)); tested += 1
    if deg != 2*max(d1, d2): bad += 1; print("bad", d1, d2, q1, q2, deg)
print("tested", tested, "mismatches", bad)
