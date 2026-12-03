# Small geodesic disk radius r at a point of curvature K (metric dr^2 + phi^2 dth^2, phi = r - K r^3/6 + c r^5):
import sympy as sp
r,K,c=sp.symbols('r K c',real=True)
phi=r-K*r**3/6+c*r**5
L=2*sp.pi*phi
A=sp.integrate(2*sp.pi*phi,(r,0,r))
print("L^2 - (4 pi A - K A^2) =", sp.series(sp.expand(L**2-(4*sp.pi*A-K*A**2)),r,0,7))
# Hence I_A^2(T) <= 1 - (kT-1)A/(4pi-A) + O(A^2), while 1 - f_T <= E e^{-BT} = O(A e^{-(4pi-A)T/A}).
