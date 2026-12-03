from sympy import *
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from probe1 import W_true
def bg(c,i):
    n=len(c)-1
    P=prod([c[n]-c[k] for k in range(n)])
    if i==n: return Integer(1)
    if i==0: return (-1)**n*P/prod([c[n-k]-c[0] for k in range(n)])
    return P/((-1)**(n-i)*prod([c[i]-c[k] for k in range(n+1) if k!=i]))
c=[Rational(i) for i in range(4)];n=3
W=W_true(c)
print(W)
print([bg(c,i) for i in range(4)])
for i in range(4):
  for j in range(4):
    if i!=j: print(i,j,W[i,j], (-1)**(j-i)*bg(c,i)/(c[j]-c[i])/bg(c,j), Rational(1,1)*binomial(n,i)/binomial(n,j)*(-1)**(j-i)/(j-i))
