import sympy as sp
e,n,i=sp.symbols('e n i',integer=True)
cX=e-(n+1)
degg=sp.solve(sp.Eq(-e*(n-1-i)+sp.Symbol('d'),cX),sp.Symbol('d'))[0]
print("deg g =",sp.expand(degg), "matches", sp.simplify(degg-(e*(n-i)-(n+1)))==0)
degf=e*(i+1)-(n+1)
print("deg f + deg g - (n+1)(e-2) =",sp.expand(degf+degg-(n+1)*(e-2)))
# C22: R = b*K*r_{f ftilde}, r linear, b^2=1
b,K,r,U=sp.symbols('b K r U',nonzero=True)
c=b*U/(r*K)
R=b*K*(c*r)
print("R - U =",sp.simplify(R.subs(b**2,1)-U), "(b^2 term:",sp.expand(R),")")
