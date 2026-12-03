"""Orchestrator's independent re-check of the batch-B witness for C13/C38.
phi(x) = (1 + (2-i) x^3) / (x^2 (x^3 - (2+i))) over C, k = R.
(1) phi(zeta x) = zeta phi(x) for zeta^3 = 1;  (2) h(x) = -1/conj(x) commutes with phi;
(3) Aut(phi) in PGL2(C): every automorphism permutes the 6 fixed points of phi; enumerate
    Mobius maps sending 3 fixed points to 3 fixed points and test commutation;
(4) the real structures commuting with phi are h∘a, a in Aut(phi) (a∘h too); none has a real point."""
import itertools, cmath, random
import numpy as np
import sympy as sp
x = sp.symbols('x')
I = sp.I
phi = (1 + (2 - I) * x**3) / (x**2 * (x**3 - (2 + I)))
z = sp.exp(2 * sp.pi * I / 3)
print("(1) phi(zeta x) - zeta phi(x) =", sp.simplify(phi.subs(x, z * x) - z * phi))
f = sp.lambdify(x, phi, 'numpy')
def h(w): return -1 / np.conj(w)
pts = [complex(random.uniform(-2, 2), random.uniform(-2, 2)) for _ in range(5)]
print("(2) max |phi(h(w)) - h(phi(w))| =", max(abs(f(h(w)) - h(f(w))) for w in pts))
print("    degree:", max(sp.degree(sp.numer(sp.together(phi)), x), sp.degree(sp.denom(sp.together(phi)), x)))
num, den = sp.fraction(sp.together(phi))
fix = [complex(r) for r in sp.Poly(sp.expand(num - x * den), x).nroots()]
fix.append(None)  # infinity: deg num = 3 < deg den = 5 -> phi(oo)=0, so oo not fixed
fix = [p for p in fix if p is not None]
print("    finite fixed points:", len(fix), "(phi(oo) = 0, so oo is not fixed)")
def mobius_from(p, q):
    # unique Mobius sending p0,p1,p2 -> q0,q1,q2 (all finite)
    def to_std(a, b, c):  # maps a->0, b->1, c->oo
        return np.array([[ (b - c), -a * (b - c)], [ (b - a), -c * (b - a)]], dtype=complex)
    A = to_std(*p); B = to_std(*q)
    return np.linalg.inv(B) @ A
def app(M, w): return (M[0, 0] * w + M[0, 1]) / (M[1, 0] * w + M[1, 1])
autos = []
test = [complex(random.uniform(-2, 2), random.uniform(-2, 2)) for _ in range(6)]
for q in itertools.permutations(range(len(fix)), 3):
    M = mobius_from(fix[:3], [fix[i] for i in q])
    if max(abs(app(M, f(w)) - f(app(M, w))) for w in test) < 1e-6:
        autos.append(M / np.sqrt(np.linalg.det(M)))
print("(3) |Aut(phi)| =", len(autos))
# (4) antiholomorphic g = a∘h or h∘a; real points: g(w) = w
bad = 0
for M in autos:
    for g in (lambda w, M=M: app(M, h(w)), lambda w, M=M: h(app(M, w))):
        # search for fixed points numerically on a grid
        grid = [complex(a, b) for a in np.linspace(-4, 4, 161) for b in np.linspace(-4, 4, 161)]
        m = min(abs(g(w) - w) for w in grid if w != 0)
        if m < 1e-2: bad += 1
        print("    min |g(w)-w| on grid:", round(m, 4))
print("(4) real structures commuting with phi that have real points:", bad)
