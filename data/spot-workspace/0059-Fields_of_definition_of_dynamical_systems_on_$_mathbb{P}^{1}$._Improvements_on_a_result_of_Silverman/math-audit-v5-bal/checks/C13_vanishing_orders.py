# C13: under P^D(k_xi)=empty, the paper claims 2a + n deg q1 - n deg q2 = 0, i.e. ord_0(phi) = ord_inf(phi).
# Counterexample (k=R, K=C): phi(x) = (1 + conj(c) x^3)/(x^2 (x^3 - c)), c = 2+i.
#   normal form: n=3, a=-2, q1 = conj(c)^(1/3) x + 1 (prod = 1+conj(c)x^3), q2 = x - c^(1/3) (prod = x^3 - c).
# The semilinear h(x) = -1/conj(x) commutes with phi (h in N_phi), swaps 0 and inf.
# Invariance under h forces the LOCAL exponents to agree (a = a + n(d1-d2)), not ord_0 = ord_inf.
import sympy as sp
x, X, y = sp.symbols('x X y')
c = 2 + sp.I; cb = sp.conjugate(c)
phi = (1 + cb*x**3)/(x**2*(x**3 - c)); phibar = (1 + c*x**3)/(x**2*(x**3 - cb))
z = sp.Rational(-1,2) + sp.sqrt(3)*sp.I/2
print("phi(z x) = z phi(x):", sp.simplify(sp.expand_complex(phi.subs(x, z*x) - z*phi)) == 0)
print("h o phi = phi o h  (h(x)=-1/conj x):", sp.simplify(phi.subs(x, -1/X) + 1/phibar.subs(x, X)) == 0)
n, a, d1, d2 = 3, -2, 1, 1
ord0 = sp.limit(sp.log(sp.Abs(phi.subs(x, sp.Rational(1, 10**6))))/sp.log(sp.Rational(1, 10**6)), x, 0)
# exact orders via leading terms
num, den = sp.fraction(sp.together(phi))
P, Q = sp.Poly(num, x), sp.Poly(den, x)
ord_0 = min(m[0] for m in P.monoms()) - min(m[0] for m in Q.monoms())
ord_inf = Q.degree() - P.degree()
print("ord_0(phi) =", ord_0, " ord_inf(phi) =", ord_inf)
print("paper's quantity 2a + n d1 - n d2 =", 2*a + n*d1 - n*d2)
print("local exponent at 0: a =", a, "; local exponent at inf: a + n(d1-d2) =", a + n*(d1-d2))
# P^D = P^1/mu_3, coordinate u = x^3; h induces u -> (-1/conj x)^3 = -1/conj(u): no fixed points (u*conj(u) = -1)
print("induced real structure on u=x^3: u -> -1/conj(u)  => P^D(R) = empty")
