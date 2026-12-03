import numpy as np, sympy as sp
# C23: (a,b) in closed bidisc lies on disc (M_a, M_b) attached to T^2, M_a(z)=(z+a)/(1+conj(a) z)
rng = np.random.default_rng(0); worst = 0
for _ in range(2000):
    a, b = [r*np.exp(2j*np.pi*u) for r, u in zip(rng.uniform(0, 0.999, 2), rng.uniform(0, 1, 2))]
    z = np.exp(1j*np.linspace(0, 2*np.pi, 200))
    M = lambda c: (z+c)/(1+np.conj(c)*z)
    worst = max(worst, np.max(np.abs(np.abs(M(a))-1)), np.max(np.abs(np.abs(M(b))-1)))
print("C23 max ||M|-1| on circle:", worst)
# C26: |e^{i pi t}-1| = 2 sin(pi t/2), derivative pi cos(pi t/2) > 0 on [0,1)
t = sp.symbols('t', real=True)
expr = sp.Abs(sp.exp(sp.I*sp.pi*t)-1)
print("C26 identity check:", [sp.N(expr.subs(t, v) - 2*sp.sin(sp.pi*v/2)) for v in [0, sp.Rational(1,3), sp.Rational(1,2), 1]])
print("C26 derivative of 2 sin(pi t/2):", sp.diff(2*sp.sin(sp.pi*t/2), t))
# C25: z3 = e^{i pi t} = -1 with t in [0,1] forces t = 1, then |z1| = 1 != 0
print("C25 solutions t in [0,1] of e^{i pi t} = -1:", sp.solveset(sp.Eq(sp.cos(sp.pi*t), -1), t, sp.Interval(0, 1)))
