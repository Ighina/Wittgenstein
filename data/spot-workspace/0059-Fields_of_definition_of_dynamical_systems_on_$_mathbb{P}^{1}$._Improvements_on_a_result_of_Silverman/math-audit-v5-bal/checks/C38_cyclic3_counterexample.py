# Candidate counterexample to "non-trivial stabilizer => descends to P^1_{k_xi}" (k=R, K=C).
# phi(x) = (1 + conj(c) x^3) / (x^2 (x^3 - c)),  c = 2+i.  Commutes with x->zeta3 x and with the
# antipodal anti-holomorphic involution h(x) = -1/conj(x).
import itertools, random
import sympy as sp
import numpy as np

x, X = sp.symbols('x X')
c = 2 + sp.I
cb = sp.conjugate(c)
phi = (1 + cb*x**3) / (x**2*(x**3 - c))
phibar = (1 + c*x**3) / (x**2*(x**3 - cb))      # coefficients conjugated
z3 = sp.Rational(-1, 2) + sp.sqrt(3)*sp.I/2

print("deg phi:", max(sp.degree(sp.numer(sp.together(phi)), x), sp.degree(sp.denom(sp.together(phi)), x)))
print("phi(z3 x) - z3 phi(x) == 0 :", sp.simplify(sp.expand_complex(phi.subs(x, z3*x) - z3*phi)) == 0)
# h o phi = phi o h with h(x) = -1/conj(x):  phi(-1/X) == -1/phibar(X), X = conj(x)
print("phi(-1/X) + 1/phibar(X) == 0 :", sp.simplify(phi.subs(x, -1/X) + 1/phibar.subs(x, X)) == 0)

# ---- numerics: holomorphic stabilizer A_phi and antiholomorphic commuting maps
f = sp.lambdify(x, phi, 'numpy'); fb = sp.lambdify(x, phibar, 'numpy')
num, den = sp.fraction(sp.together(phi - x))
fix = np.roots([complex(t) for t in sp.Poly(sp.expand(num), x).all_coeffs()])
numb, _ = sp.fraction(sp.together(phibar - x))
fixb = np.roots([complex(t) for t in sp.Poly(sp.expand(numb), x).all_coeffs()])
print("fixed points:", len(fix), "(inf not fixed: phi(inf)=0)")

def mob_from(p, q):
    # Mobius matrix sending p0,p1,p2 -> q0,q1,q2
    def to_std(a):  # sends a0->0, a1->inf, a2->1
        a0, a1, a2 = a
        return np.array([[1, -a0], [1, -a1]], dtype=complex) * np.array([[(a2 - a1)], [(a2 - a0)]])
    A = to_std(p); B = to_std(q)
    return np.linalg.inv(B) @ A
def app(M, z): return (M[0,0]*z + M[0,1])/(M[1,0]*z + M[1,1])
rng = np.random.default_rng(0)
pts = rng.normal(size=8) + 1j*rng.normal(size=8)

def collect(src, dst, F_src, F_dst):
    found = []
    for tri in itertools.permutations(range(6), 3):
        M = mob_from(src[:3], dst[list(tri)])
        # condition: phi o M = M o F_src   (holomorphic case F_src = phi; anti case F_src = phibar)
        ok = all(abs(F_dst(app(M, z)) - app(M, F_src(z))) < 1e-7*(1+abs(F_dst(app(M, z)))) for z in pts)
        if ok:
            M = M / np.sqrt(np.linalg.det(M))
            if not any(np.allclose(M, N) or np.allclose(M, -N) for N in found):
                found.append(M)
    return found

A = collect(fix, fix, f, f)
print("|A_phi| =", len(A))
for M in A: print(np.round(M, 6).tolist())
# antiholomorphic maps x -> M(conj x) commuting with phi:  phi(M(y)) = M(phibar(y))
anti = collect(fixb, fix, fb, f)
print("# antiholomorphic maps commuting with phi:", len(anti))
for M in anti:
    MMb = M @ np.conj(M)
    inv = np.allclose(MMb/MMb[0,0], np.eye(2), atol=1e-8) if abs(MMb[0,0]) > 1e-9 else False
    lam = MMb[0,0] if inv else None
    kind = ("involution, " + ("HAS real points (standard)" if lam.real > 0 else "NO real points (antipodal)")) if inv else "not an involution"
    print(np.round(M, 6).tolist(), "->", kind)

# ---- the step of l.150/155: orders of vanishing at 0 and infinity vs. the swap h(0)=inf
u = sp.symbols('u')
ord0 = -2   # phi = x^{-2} * (1+cb x^3)/(x^3-c), q1(0)q2(0) != 0
lead_inf = sp.limit(phi.subs(x, 1/u)/u**2, u, 0)
print("phi(1/u)/u^2 -> ", lead_inf, " so ord_inf(phi) = +2, ord_0(phi) = -2")
print("2a + n deg q1 - n deg q2 with a=-2,n=3,deg q1=deg q2=1:", 2*(-2) + 3*1 - 3*1)
print("h(0) = -1/conj(0) = inf, so {0} is NOT N_phi-invariant although the orders differ")
# ramification profile (for Theorem 3, third bullet)
num, den = sp.fraction(sp.together(phi))
W = sp.expand(sp.diff(num, x)*den - num*sp.diff(den, x))
print("Wronskian factor list:", sp.factor_list(W, extension=[sp.I]))
