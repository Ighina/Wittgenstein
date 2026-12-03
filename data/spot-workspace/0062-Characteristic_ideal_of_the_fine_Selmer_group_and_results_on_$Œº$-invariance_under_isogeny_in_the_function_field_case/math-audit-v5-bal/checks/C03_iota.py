# iota: 1+T -> (1+T)^{-1}. Check Phi_n(1/x) = x^{-phi(p^n)} Phi_n(x) (x=1+T), so (iota Phi_n) = (Phi_n) in Lambda.
from sympy import symbols, cyclotomic_poly, simplify, totient, expand
x=symbols('x')
for p in [3,5]:
  for n in range(0,3):
    f = x-1 if n==0 else cyclotomic_poly(p**n,x)
    d = 1 if n==0 else totient(p**n)
    r = simplify(expand(f.subs(x,1/x)*x**d)/f)
    print(p,n,"iota(Phi_n)/Phi_n * x^deg =",r)
