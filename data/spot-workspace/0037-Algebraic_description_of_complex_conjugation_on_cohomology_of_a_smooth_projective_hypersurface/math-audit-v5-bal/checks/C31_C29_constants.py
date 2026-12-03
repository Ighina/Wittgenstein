import sympy as sp
from math import factorial
ok=True
for n in range(1,14):
  for i in range(n):
    j=n-1-i
    c=sp.Rational((-1)**(i*(i+1)//2+j*(j+1)//2+n-1+j*j),factorial(i)*factorial(j))  # times e
    b=(-1)**(i*(i+1)//2+j*(j+1)//2+j*j)
    if c*(-1)**(i+j)*factorial(i)*factorial(j)!=b: ok=False;print("FAIL",n,i,j)
print("C31 c_ij(-1)^(i+j) i! j! = b_ij e for all n<=13:",ok)
e,r,n=sp.symbols('e r n',positive=True); tpi=sp.Symbol('T')  # T=2*pi*i
lhs=tpi**n/(e-1)*(e-1)**(n+1)*r
print("C29 residue combo - (2.16):",sp.simplify(lhs-tpi**n*(e-1)**n*r))
b=sp.Symbol('b')
print("final step (2.15)->(2.16):",sp.simplify(b*e/tpi*tpi**n*(e-1)**n*r - b*tpi**(n-1)*e*(e-1)**n*r))
# C26: int w^eta = p^T Q q for canonical basis: Q^{-T} == Q
for g in range(1,5):
  Q=sp.zeros(2*g); Q[:g,g:]=sp.eye(g); Q[g:,:g]=-sp.eye(g)
  print("g",g,"Q^{-T}==Q:",(Q.inv().T)==Q)
