import sympy as sp, random
from sympy import Rational as R
x,n=sp.symbols('x n')
# C16/C17 exact random
for t in range(200):
    N=random.randint(1,6); c=random.sample(range(-20,20),N+1)
    c=[R(v) for v in c]
    psi=lambda i: sp.prod([c[i]-c[k] for k in range(N+1) if k!=i])
    for i in range(N):
        assert psi(i+1)/psi(i)==-sp.prod([(c[i+1]-c[k])/(c[i]-c[k]) for k in range(N+1) if k not in(i,i+1)])
    for i in range(N+1):
        for j in range(N+1):
            assert psi(j)/psi(i)==1/(psi(i)/psi(j))
print("C16,C17 ok")
# C18/C19 counts
G=(n+1)**2; W=3*n**2+7*n
t32=sp.expand(G+2*n**2+4*n+n**2+n+W); t33=sp.expand(G+2*n**2+n**2+n+W)
print("3.2 sum",t32,"paper 7n^2+15n diff",sp.expand(7*n**2+15*n-t32))
print("3.3 sum",t33,"paper 7n^2+9n diff",sp.expand(7*n**2+9*n-t33))
print("totals diff stated",6*n,"vs W~ step diff", sp.expand((2*n**2+4*n+n**2+n)-(2*n**2+n**2+n)))
# C20 radau
for N in range(1,5):
    for (a,b) in [(N-1,N-1),(N,N-1)]:
        p=sp.diff(x**(N-1)*(x-1)**N,x,b if a==N-1 else N)
        print("N",N,"deriv order",b if a==N-1 else N,"->",sp.factor(p),"deg",sp.degree(p,x) if p!=0 else None)
