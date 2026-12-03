import sympy as sp
from sympy import Matrix, Rational as R
for cs in ([3,1,4,9,2],[0,1,3,2],[5,1,2,0]):
    n=len(cs)-1
    V=Matrix(n+1,n+1,lambda i,j:cs[j]**i); H=Matrix(n+1,n+1,lambda i,j: i if j==i-1 else 0)
    W=V.inv()*H*V
    P=lambda i: sp.prod([cs[i]-cs[k] for k in range(n+1) if k!=i])
    bad=[(i,j,W[i,j],R(P(j),(cs[j]-cs[i])*P(i))) for i in range(n+1) for j in range(n+1) if i!=j and W[i,j]!=R(P(j),(cs[j]-cs[i])*P(i))]
    d=[(i,W[i,i],sum(R(1,cs[i]-cs[k]) for k in range(n+1) if k!=i)) for i in range(n+1) if W[i,i]!=sum(R(1,cs[i]-cs[k]) for k in range(n+1) if k!=i)]
    print(cs,"offdiag bad",bad[:3],"diag bad",d[:3])
