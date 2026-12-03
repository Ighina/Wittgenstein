# Under dg/dt = 2(1-K) g, with g = e^{2u} g_flat locally: u_t = 1-K, K = -e^{-2u} Lap0 u.
# Check K_t = Lap_g K + 2K(K-1), Lap_g = e^{-2u} Lap0.
import sympy as sp
x,y,t=sp.symbols('x y t',real=True)
u=sp.Function('u')(x,y,t)
lap0=lambda F: sp.diff(F,x,2)+sp.diff(F,y,2)
K=-sp.exp(-2*u)*lap0(u)
Kt=sp.diff(K,t).subs(sp.Derivative(u,t),1-K)
# substitute u_t inside derivatives: compute via chain explicitly
ut=1-K
Kt=-sp.exp(-2*u)*(-2*ut*lap0(u)+lap0(ut))
rhs=sp.exp(-2*u)*lap0(K)+2*K*(K-1)
print("K_t - (Lap K + 2K(K-1)) =", sp.simplify(sp.expand(Kt-rhs)))
# At a plateau point of the max (K = kappa0 constant near x, so Lap K = 0): dK/dt = 2 kappa0 (kappa0-1)
for k0 in [sp.Rational(11,10), 2, 3]:
    print(f"kappa0={k0}: d/dt K at plateau = {2*k0*(k0-1)} ; d/dt of (3.2) bound 1+(k0-1)e^-2t at 0 = {-2*(k0-1)}")
