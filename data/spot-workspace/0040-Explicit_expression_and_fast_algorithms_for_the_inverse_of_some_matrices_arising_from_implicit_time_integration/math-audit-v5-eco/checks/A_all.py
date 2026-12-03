import sympy as sp, random
from sympy import Rational as R, prod
def W_true(c):
    n=len(c)-1
    V=sp.Matrix(n+1,n+1,lambda k,j:c[j]**k)
    H=sp.zeros(n+1,n+1)
    for i in range(1,n+1): H[i,i-1]=i
    return V.inv()*H*V
def Bgen(c,i):
    n=len(c)-1
    if i==n: return 1
    if i==0: return (-1)**n*prod([c[n]-c[k] for k in range(n)])/prod([c[n-k]-c[0] for k in range(n)])
    return prod([c[n]-c[k] for k in range(n)])/((-1)**(n-i)*prod([c[i]-c[k] for k in range(n+1) if k!=i]))
def sigma(vals,m):
    from itertools import combinations
    return sum(prod(s) for s in combinations(vals,m)) if m>0 else 1
bad={}
for t in range(200):
    n=random.randint(1,5)
    c=random.sample(range(-9,10),n+1); c=[R(x) for x in c]
    W=W_true(c)
    for i in range(n+1):
        for j in range(n+1):
            # Lemma 2.1 LHS
            others=[c[l] for l in range(n+1) if l!=i]
            lhs=sum((-1)**(n-k)*k*c[j]**(k-1)*sigma(others,n-k) for k in range(1,n+1))
            if i!=j:
                if lhs!=prod([c[j]-c[k] for k in range(n+1) if k!=j]): bad['L21 stmt (k!=j)']=(c,i,j,lhs,prod([c[j]-c[k] for k in range(n+1) if k!=j]))
                if lhs!=prod([c[j]-c[k] for k in range(n+1) if k not in(i,j)]): bad['L21 proof']=1
                w=prod([c[j]-c[k] for k in range(n+1) if k!=j])/(c[j]-c[i])/prod([c[i]-c[k] for k in range(n+1) if k!=i])
                if w!=W[i,j]: bad['T22 prod']=(c,i,j)
                w2=sp.Integer(-1)**(j-i)*Bgen(c,i)/(c[j]-c[i])/Bgen(c,j)
                if w2!=W[i,j]: bad['T22 binom']=(c,i,j,w2,W[i,j])
            else:
                if W[i,i]!=sum(1/(c[i]-c[k]) for k in range(n+1) if k!=i): bad['T22 diag']=1
for n in range(1,7):
    c=[R(k) for k in range(n+1)]
    W=W_true(c)
    for i in range(n+1):
        if Bgen(c,i)!=sp.binomial(n,i): bad.setdefault("B!=binom",[]).append((n,i,Bgen(c,i)))
        for j in range(n+1):
            if i!=j and W[i,j]!=R(int(sp.Integer(-1)**(j-i))*sp.binomial(n,i),(j-i)*sp.binomial(n,j)): bad['C23 off']=(n,i,j)
            if i==j and W[i,i]!=sum(R(1,p) for p in range(1,i+1))-sum(R(1,p) for p in range(1,n-i+1)): bad['C23 diag']=(n,i)
print(bad)
