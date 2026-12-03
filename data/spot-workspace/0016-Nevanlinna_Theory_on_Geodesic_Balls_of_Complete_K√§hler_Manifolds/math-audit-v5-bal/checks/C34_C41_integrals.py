import sympy as sp
t,r,s=sp.symbols('t r s',positive=True)
I=sp.integrate(t*sp.log(r/t),(t,0,r))
print("C34: int_0^r t log(r/t) dt =",sp.simplify(I), " equals r^2/4:",sp.simplify(I-r**2/4)==0)
rho=sp.symbols('rho',positive=True)
F=sp.integrate(1/(1-s),(s,0,rho))
print("C41: int_0^rho 1/(1-s) ds =",sp.simplify(F)," finite for rho<1; limit rho->1-:",sp.limit(F,rho,1,'-'))
