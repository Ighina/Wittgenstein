# Checks C28-C30, C32-C35 (Section 3 recurrences / formulas) with exact rationals.
import random, sympy as sp
from fractions import Fraction as F
from math import prod
def R(v): v=F(v); return sp.Rational(v.numerator,v.denominator)
x=sp.symbols('x')
def check(c):
    n=len(c)-1
    # C28: beta recurrence
    beta={ (1,0):-c[0], (1,1):F(1)}
    for m in range(1,n+1):
        beta[(m+1,m+1)]=F(1)
        for i in range(0,m+1):
            beta[(m+1,i)]=(beta[(m,i-1)] if i>=1 else 0)-c[m]*beta[(m,i)]
    a=[beta[(n+1,k)] for k in range(n+2)]
    phi=sp.Poly(sp.prod([x-sp.Rational(ci.numerator,ci.denominator) for ci in c]),x)
    ok28 = [sp.Rational(v.numerator,v.denominator) for v in a]==list(reversed(phi.all_coeffs()))
    ok29=True; psi=[]
    for i in range(n+1):
        b=[0]*(n+2)
        for k in range(n,-1,-1): b[k]=a[k+1]+c[i]*b[k+1]
        psii=sp.Poly(sp.prod([x-sp.Rational(ck.numerator,ck.denominator) for k,ck in enumerate(c) if k!=i]),x)
        ok29 &= [sp.Rational(v.numerator,v.denominator) for v in b[:n+1]]==list(reversed(psii.all_coeffs()))
        # Horner psi_i(c_i)
        h=F(0)
        for k in range(n,-1,-1): h=h*c[i]+b[k]
        psi.append(h)
        assert h==prod(c[i]-c[k] for k in range(n+1) if k!=i)
    # C30: W=V^-1 H V vs (3.1)
    N=n+1
    V=sp.Matrix(N,N,lambda k,j: sp.Rational(c[j].numerator,c[j].denominator)**k)
    H=sp.Matrix(N,N,lambda i,j: i if i==j+1 else 0)
    W=V.inv()*H*V
    W31=sp.Matrix(N,N,lambda i,j: (sp.Rational(1)/(R(c[j]-c[i]))*R(psi[j]/psi[i])) if i!=j else sum(R(1/(c[i]-c[k])) for k in range(N) if k!=i))
    ok30 = (W-W31)==sp.zeros(N,N)
    G=[[F(1) if i==k else c[i]-c[k] for k in range(N)] for i in range(N)]
    ok32=all(psi[i]==prod(G[i]) for i in range(N))
    Wt=[[psi[j]/psi[i] for j in range(N)] for i in range(N)]
    W35=sp.Matrix(N,N,lambda i,j: R(Wt[i][j]/(c[j]-c[i])) if i!=j else R(sum(1/G[i][k] for k in range(N) if k!=i)))
    ok33=(W-W35)==sp.zeros(N,N)
    ok34=all(Wt[0][j]==prod(G[j][k]/G[0][k] for k in range(N)) for j in range(N))
    g=[None]+[1/Wt[0][i] for i in range(1,N)]
    ok35=all(Wt[i][j]==Wt[0][j]*g[i] for i in range(1,N) for j in range(N))
    return ok28,ok29,ok30,ok32,ok33,ok34,ok35
random.seed(1)
res=[]
for n in [1,2,3,4,5,6]:
    for t in range(3):
        c=random.sample(range(-20,21),n+1); c=[F(v,random.randint(1,5)) for v in c]
        if len(set(c))<n+1: continue
        r=check(c); res.append(all(r))
        if not all(r): print('FAIL',n,c,r)
print('C28,C29,C30,C32,C33,C34,C35 all hold on',sum(res),'of',len(res),'random exact instances (n=1..6)')
print('c_i=i n=4:',check([F(i) for i in range(5)]))
