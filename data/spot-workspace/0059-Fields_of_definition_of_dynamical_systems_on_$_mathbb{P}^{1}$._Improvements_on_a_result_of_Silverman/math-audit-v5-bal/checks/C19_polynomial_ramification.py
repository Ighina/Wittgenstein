"""C19 / C37: does every polynomial ξ either contain x^d or have a UNIQUE point of
ramification index d (paper l.44, l.242)?  Test phi = x^3 + 1 over Q-bar."""
import sympy as sp
x = sp.symbols('x')
phi = x**3 + 1
d = sp.degree(phi, x)
# ramification index at finite c = multiplicity of c as root of phi - phi(c)
crit = sp.solve(sp.diff(phi, x), x)
idx = {}
for c in set(crit):
    idx[c] = sp.roots(sp.Poly(phi - phi.subs(x, c), x))[c]
idx['oo'] = d  # polynomial: infinity totally ramified
print("ramification indices > 1:", idx)
print("points with index d =", d, ":", [p for p, e in idx.items() if e == d])
# counts per e
from collections import Counter
cnt = Counter(idx.values())
print("count of points per index e>=2:", dict(cnt), "-> any odd?", any(v % 2 for v in cnt.values()))
# Not conjugate to x^3: number of superattracting fixed points is a conjugacy invariant.
fp = sp.Poly(phi - x, x).nroots()
mult = [complex(sp.diff(phi, x).subs(x, r)) for r in fp]
print("finite fixed points of x^3+1:", fp, "multipliers:", mult)
print("x^3+1: superattracting fixed points = 1 (only oo);  x^3: 0 and oo (2) -> not conjugate")
# stabiliser: Mobius g commuting with phi must fix oo (unique superattracting fixed pt)
# and 0 (the other critical point), so g = u x;  g^-1 phi g = u^2 x^3 + 1/u
u = sp.symbols('u')
print("u with u^2 x^3 + 1/u == x^3 + 1:", sp.solve([u**2 - 1, 1/u - 1], u))
print("degree", d, "odd; stabiliser trivial; no e with odd count -> none of Theorem 3's conditions hold")
