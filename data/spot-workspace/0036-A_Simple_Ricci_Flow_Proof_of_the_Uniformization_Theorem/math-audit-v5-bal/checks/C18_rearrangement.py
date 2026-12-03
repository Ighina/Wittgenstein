import sympy as sp, random
A,k0,kT,x=sp.symbols('A k0 kT x',positive=True)  # x = e^{-BT}
pi=sp.pi
E=(k0-1)*A**2/(4*pi*A-k0*A**2)
X=(4*pi*A-kT*A**2)/(4*pi*A-A**2)
f=1/(1+x*E)
# check consistency of e^{-C} with line 89
print("1/(1+E) - (4piA-k0A^2)/(4piA-A^2) =", sp.simplify(1/(1+E)-(4*pi*A-k0*A**2)/(4*pi*A-A**2)))
# X - f  times positive factor  vs  LHS(3.3)-RHS(3.3)
lhs33=x*(4*pi*A-kT*A**2)/(4*pi*A-k0*A**2); rhs33=(kT-1)/(k0-1)
ratio=sp.simplify((X-f)/(lhs33-rhs33))
print("(X-f)/((3.3)LHS-RHS) =", sp.factor(ratio))
# random sign test of equivalence
import math
fXf=sp.lambdify((A,k0,kT,x),X-f); f33=sp.lambdify((A,k0,kT,x),lhs33-rhs33)
bad=0
for _ in range(20000):
    k0v=1+random.uniform(1e-3,5); kTv=random.uniform(0.1,6)
    Av=random.uniform(1e-4,min(4*math.pi/k0v,4*math.pi/kTv)*0.999); xv=random.uniform(0,1)
    d1=fXf(Av,k0v,kTv,xv); d2=f33(Av,k0v,kTv,xv)
    a=d1>=0; b=d2>=0
    if a!=b and abs(d1)>1e-12: bad+=1
print("equivalence violations:",bad)
