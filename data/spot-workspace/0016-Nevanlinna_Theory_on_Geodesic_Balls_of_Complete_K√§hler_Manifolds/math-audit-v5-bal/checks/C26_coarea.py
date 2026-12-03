# Planar model S=C, form dz, conformal metric ds^2 = lam^2 |dz|^2 (constant lam).
# ||dz||_h = 1/lam (Lemma 2.12 consistency: ||S|| dsigma/(2 pi r) = dtheta/2pi = harmonic measure).
# k = 1. True:  int_{D(r)} k dV = lam^2 pi r^2.   Paper l.490: int_0^r dt int_{C(t)} k dsigma_t = int_0^r lam*2 pi t dt.
import sympy as sp
lam,r,t,th=sp.symbols('lambda r t theta',positive=True)
true=sp.integrate(sp.integrate(lam**2*t,(th,0,2*sp.pi)),(t,0,r))
paper=sp.integrate(sp.integrate(lam*t,(th,0,2*sp.pi)),(t,0,r))
print("int_D k dV            =",true)
print("paper int dt int dsig =",paper)
print("ratio true/paper      =",sp.simplify(true/paper),"= 1/||S||  (co-area weight 1/|grad|L|| missing)")
print("lam=2, r=1:",true.subs({lam:2,r:1}),"vs",paper.subs({lam:2,r:1}))
# consistency of Lemma 2.12 in this model
print("Lemma 2.12 check: ||S|| dsigma/(2 pi r) per dtheta =",sp.simplify((1/lam)*lam*r/(2*sp.pi*r)),"= 1/(2pi) ok")
