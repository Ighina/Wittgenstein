# C35: endomorphism of P^1/A induced by phi has degree d (deg psi * |A| = |A| * d).
import sympy as sp
x, y = sp.symbols('x y')
cases = [  # (phi, quotient map q for A cyclic of order n acting x->zeta x, n)
    (x**3, x**2, 2), (x*(x**2+1)/(x**2+4), x**2, 2), (x**4*(x**3+2)/(3*x**3+1), x**3, 3)]
for phi, q, n in cases:
    # psi(q(x)) = q(phi(x)); find psi as rational function in y
    lhs = sp.together(q.subs(x, phi))
    num, den = sp.fraction(lhs)
    psi = sp.together(lhs.subs(x, y**sp.Rational(1, n)))
    psi = sp.simplify(psi)
    pn, pd = sp.fraction(sp.together(psi))
    dphi = max(sp.degree(sp.fraction(sp.together(phi))[0], x), sp.degree(sp.fraction(sp.together(phi))[1], x))
    dpsi = max(sp.degree(pn, y), sp.degree(pd, y))
    print(f"phi={phi}, n={n}: deg phi={dphi}, psi={psi}, deg psi={dpsi}")
