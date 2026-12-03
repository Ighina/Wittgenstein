# A Q_p-vector space with Gamma-action can have Phi_n-torsion: V = Q[C_{p^n}] (regular rep).
# dim V[Phi_n] = phi(p^n) > 0.  At n=0, Phi_0=T=gamma-1 acts as 0 on any module with trivial action.
from sympy import Matrix, eye, symbols, cyclotomic_poly, Poly
x=symbols('x')
for p,n in [(3,1),(3,2),(5,1)]:
  N=p**n
  G=Matrix(N,N,lambda i,j: 1 if i==(j+1)%N else 0)
  c=Poly(cyclotomic_poly(N,x),x).all_coeffs()[::-1]
  M=sum((c[k]*G**k for k in range(len(c))), Matrix.zeros(N,N))
  print(p,n,"dim ker Phi_n(gamma) on Q[C_{p^n}] =",N-M.rank())
