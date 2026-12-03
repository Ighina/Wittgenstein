import sympy as sp
D,A,r,t=sp.symbols('D A r t',positive=True); n=sp.symbols('n',integer=True,nonnegative=True)
s=sp.summation(D*(D/A)**n*sp.exp(-r*t)*(r*t)**n/sp.factorial(n),(n,0,sp.oo))
print("sum =",sp.simplify(s)); print("diff =",sp.simplify(s-D*sp.exp(-r*t*(1-D/A))))
