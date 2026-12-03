import sympy as sp
x,y=sp.symbols('x y',real=True)
u=sp.Function('u')(x,y); H=sp.Function('h',positive=True)(x,y)
dzdzb=lambda F:(sp.diff(F,x,2)+sp.diff(F,y,2))/4
# coefficients of dz^dzbar
ddc = sp.I/(2*sp.pi)*dzdzb(u)
Lap = 2/H*dzdzb(u); dV = sp.I*H
print("C15 ddc - (1/4pi) Lap dV:", sp.simplify(ddc - Lap*dV/(4*sp.pi)))
# Riemannian check: dV = i h dz^dzb = 2h dx dy -> metric 2h|dz|^2; LB = (1/(2h)) Delta_E
print("C15 Delta consistency:", sp.simplify(Lap - (sp.diff(u,x,2)+sp.diff(u,y,2))/(2*H)))
s,r=sp.symbols('s r',positive=True); X=sp.symbols('X')
g=sp.log(r/s)/sp.pi
print("C16:", sp.simplify(sp.log(r/s)*X/(4*sp.pi) - sp.Rational(1,4)*g*X))
# C19
R = -sp.I/(2*sp.pi)*dzdzb(sp.log(H)); K = -dzdzb(sp.log(H))/H; alpha=sp.I/sp.pi*H
print("C19 2R-K alpha:", sp.simplify(2*R-K*alpha))
# Gauss curvature of metric lam|dz|^2 with lam=2h : -(1/(2 lam)) Delta_E log lam
lam=2*H; Kg=-(sp.diff(sp.log(lam),x,2)+sp.diff(sp.log(lam),y,2))/(2*lam)
print("C19 K equals true Gauss curv:", sp.simplify(K-Kg), "; -1/2 Lap log h:", sp.simplify(K+sp.Rational(1,2)*2/H*dzdzb(sp.log(H))))
print("C20:", sp.simplify(sp.log(r/s)*K*alpha/2 - sp.Rational(1,2)*g*K*dV))
# Green function check (Lemma 2.11, used by C16): -1/2 * flux: int Lap g dV over small disc = int Delta_E g dxdy = -2 * (1/pi)*pi ... 
print("Green mass: -1/2 * int Delta_E((1/pi)log(r/|z|)) =", sp.Rational(-1,2)*(-sp.Integer(1)/sp.pi)*2*sp.pi)
