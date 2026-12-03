# Lemma 2.11: with Delta=(2/h) d^2/dzdzbar, dV = i h dz^dzbar = 2h dxdy, check -1/2 Delta g = delta_o for g=(1/pi)log(r/|L|).
# Distributional mass = -1/2 * flux of grad_E g through small circle (Delta dV = Delta_E dxdy, h cancels).
import sympy as sp
x,y,r,eps,t=sp.symbols('x y r epsilon t',positive=True)
h=sp.Function('h')(x,y)
g=(1/sp.pi)*sp.log(r/sp.sqrt(x**2+y**2))
lap=(2/h)*sp.Rational(1,4)*(sp.diff(g,x,2)+sp.diff(g,y,2))
print("Delta g away from o:", sp.simplify(lap))
# flux of grad_E g outward through |z|=eps
gr=sp.diff(g,x)*x/sp.sqrt(x**2+y**2)+sp.diff(g,y)*y/sp.sqrt(x**2+y**2)
flux=sp.integrate(sp.simplify(gr.subs({x:eps*sp.cos(t),y:eps*sp.sin(t)}))*eps,(t,0,2*sp.pi))
print("integral of Delta g dV over small disc =", sp.simplify(flux), " => -1/2 * that =", sp.simplify(-flux/2))
