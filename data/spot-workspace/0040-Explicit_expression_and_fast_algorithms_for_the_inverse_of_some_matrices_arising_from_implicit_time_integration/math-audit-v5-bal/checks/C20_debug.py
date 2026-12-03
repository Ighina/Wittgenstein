import sympy as sp
from sympy import Rational as R
c=[0,R(1,2),R(2),R(5)]; n=3
def P(i): return sp.prod([c[i]-c[k] for k in range(n+1) if k!=i])
Q=sp.prod([c[n]-c[k] for k in range(n)])
def b(i): return 1 if i==n else Q/((-1)**(n-i)*P(i))
V=sp.Matrix(n+1,n+1,lambda k,j:c[j]**k); H=sp.Matrix(n+1,n+1,lambda i,j:i if i==j+1 else 0)
W=V.inv()*H*V
for i in range(1,n+1):
  for j in range(1,n+1):
    if i!=j:
      cl=sp.Integer(-1)**(i-j)/(c[i]-c[j])*b(j)/b(i)
      print(i,j,W[j,i],cl, "P(n)=",P(n),"Q=",Q)
