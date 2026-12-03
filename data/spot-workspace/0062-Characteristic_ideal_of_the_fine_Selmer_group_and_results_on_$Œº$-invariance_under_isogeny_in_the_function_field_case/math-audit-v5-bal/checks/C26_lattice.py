# Z_p[C_p] (a lattice in Q_p + Q_p(zeta_p), i.e. "Lambda/Phi_0 + Lambda/Phi_1 up to finite")
# vs Lambda/Phi_0 (+) Lambda/Phi_1 = Z_p (+) Z_p[zeta_p]: compare coinvariants M/(gamma-1)M via Smith form.
from sympy import Matrix, ZZ, eye
from sympy.matrices.normalforms import smith_normal_form
p=3
# regular rep of C_p on Z^p: gamma = cyclic shift
G=Matrix(p,p,lambda i,j: 1 if i==(j+1)%p else 0)
print("Z[C_p]: SNF(gamma-1) =", smith_normal_form(G-eye(p),domain=ZZ).diagonal())
# Z (+) Z[zeta_p]: gamma=1 on Z, companion matrix of Phi_p(x)=1+x+...+x^{p-1} on Z[zeta]
C=Matrix.zeros(p-1,p-1)
for i in range(1,p-1): C[i,i-1]=1
for i in range(p-1): C[i,p-2]=-1
D=Matrix.diag(Matrix([[1]]),C)
print("Z+Z[zeta_p]: SNF(gamma-1) =", smith_normal_form(D-eye(p),domain=ZZ).diagonal())
