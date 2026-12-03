import sympy as sp, mpmath as mp
r,t=sp.symbols('r t',positive=True); z=sp.symbols('z')
n=sp.symbols('n',integer=True,nonnegative=True)
s=sp.summation(sp.exp(-r*t)*(r*t)**n/sp.factorial(n)*z**n,(n,0,sp.oo))
print("sum =",sp.simplify(s), " diff vs exp(-rt(1-z)):",sp.simplify(s-sp.exp(-r*t*(1-z))))
# numeric check with complex z, |z|<=1, e.g. phi for J uniform on [-1,1]: phi(xi)=sin(xi)/xi; 1-phi = int(1-e^{i xi y})mu(dy)
for xi in [0.3,2.0,7.5]:
    ph=mp.sin(xi)/xi; rt=1.7
    lhs=mp.nsum(lambda k: mp.e**(-rt)*rt**k/mp.factorial(k)*ph**k,[0,mp.inf])
    integ=mp.quad(lambda y:(1-mp.e**(1j*xi*y))/2,[-1,1])
    print(xi, lhs, mp.e**(-rt*integ))
