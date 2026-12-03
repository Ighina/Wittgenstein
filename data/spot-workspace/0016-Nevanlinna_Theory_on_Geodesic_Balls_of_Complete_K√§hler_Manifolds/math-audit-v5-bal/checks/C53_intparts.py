# Intro identity: int_1^r dt/t int_{D(t)} mu = pi int_{D(r)} g_r mu - pi int_{D(1)} g_1 mu, g_r=(1/pi)log(r/|z|).
# Pointwise kernel check for a point mass at |z|=s, 0<s<r.
import sympy as sp
r=sp.Rational(7,2)
for s in [sp.Rational(1,3),sp.Integer(1)/2,sp.Rational(3,2),sp.Rational(5,2),sp.Rational(34,10)]:
    t=sp.symbols('t',positive=True)
    lhs=sp.integrate(1/t,(t,sp.Max(1,s),r)) if s<r else 0
    rhs=sp.log(r/s)-(sp.log(1/s) if s<1 else 0)
    print(s, sp.simplify(lhs-rhs))
