# C37: "If xi contains a polynomial, either xi contains x^d or xi satisfies condition (4)"
# (condition (4): exists e>=2 with an odd number of points of ramification index e).
# Test phi = x^d + c, c != 0, over Q.
import sympy as sp
x, a = sp.symbols('x a')

def ram_profile(f, d):
    """local degree at each finite ramified point (roots of f') and at infinity (= d for polynomial)."""
    crit = sp.roots(sp.Poly(sp.diff(f, x), x))  # char 0: ramified finite points = roots of f'
    prof = {}
    for r in crit:
        g = sp.Poly(sp.expand(f - f.subs(x, r)), x)
        # multiplicity of root r
        m = 0
        while sp.simplify(g.eval(r)) == 0:
            g = sp.Poly(sp.quo(g.as_expr(), x - r), x); m += 1
        prof[r] = m
    prof['oo'] = d
    return prof

for d in [2, 3, 5]:
    for c in [1, 2]:
        f = x**d + c
        prof = ram_profile(f, d)
        counts = {}
        for p, e in prof.items():
            if e >= 2: counts[e] = counts.get(e, 0) + 1
        # fixed points & multipliers (conjugacy invariant): x^d has two superattracting fixed points (0, oo)
        fix = sp.Poly(f - x, x).nroots()
        mult = [complex(sp.diff(f, x).subs(x, r)) for r in fix]
        n_superattr_finite = sum(1 for m in mult if abs(m) < 1e-12)
        print(f"phi=x^{d}+{c}: ramification points {prof}; counts by e {counts}; "
              f"odd count exists: {any(v % 2 for v in counts.values())}; "
              f"finite superattracting fixed pts: {n_superattr_finite} (x^d has 1 -> not conjugate if 0)")
