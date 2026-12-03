import sympy as sp
t=sp.symbols('t'); chi=sp.symbols('chi'); Af=sp.Function('Ar')
# dArea/dt = int 2(1-K) dV = 2 Area - 4 pi chi
sol=sp.dsolve(sp.Eq(Af(t).diff(t),2*Af(t)-4*sp.pi*chi),Af(t),ics={Af(0):4*sp.pi})
print(sol); print("chi=2:",sol.rhs.subs(chi,2)," chi=0:",sp.simplify(sol.rhs.subs(chi,0)))
