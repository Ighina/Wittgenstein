import sympy as sp, math, cmath, random
x,y=sp.symbols('x y',real=True); f=sp.Function('f')
t=x**2+y**2
P=sp.Matrix([x+sp.I*y, t, t+f(t)*x])
Vx=P.diff(x); Vy=P.diff(y)
# complex tangent iff Vy = i*Vx (first coords 1 and i force multiplier i)
d=sp.simplify(Vy-sp.I*Vx)
print("Vy - i Vx =",list(d))
print("at 0 (needs f(0)=0 for 3rd coord):",[sp.simplify(c.subs({x:0,y:0})) for c in d])
# C19: phi_n on circle lies on M given f(1/n)=0
fn=lambda s: math.exp(-1/s**2)*math.sin(math.pi/s) if s>0 else 0.0
mx=0
for n in range(1,30):
    for k in range(50):
        z=cmath.exp(2j*math.pi*k/50)/math.sqrt(n)
        s=abs(z)**2
        mx=max(mx,abs(1/n-s),abs(1/n-(s+fn(s)*z.real)))
print("C19 max residual phi_n on M:",mx)
# C20: Blaschke-reparametrised disc z=B/sqrt(n) also attached
n=3;a=0.4+0.2j
B=lambda u:u*u*(u-a)/(1-a.conjugate()*u)
mx=0
for k in range(200):
    u=cmath.exp(2j*math.pi*k/200); z=B(u)/math.sqrt(n); s=abs(z)**2
    mx=max(mx,abs(1/n-s),abs(1/n-(s+fn(s)*z.real)))
print("C20 degree-3 Blaschke disc (B/sqrt3,1/3,1/3) residual:",mx)
