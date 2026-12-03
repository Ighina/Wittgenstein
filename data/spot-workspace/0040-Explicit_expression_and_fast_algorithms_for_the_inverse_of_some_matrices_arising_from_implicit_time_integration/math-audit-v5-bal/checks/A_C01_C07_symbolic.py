# Checks C01-C07 (eqs 2.2-2.7, Lemma 2.1) symbolically / exactly.
import sympy as sp, itertools, random
from sympy import Rational as R
x=sp.symbols('x')
def e(m,vals):
    if m<0 or m>len(vals): return 0
    return sum((sp.prod(s) for s in itertools.combinations(vals,m)), sp.Integer(0))
ok={k:True for k in ['C01','C02','C03','C04','C05','C07']}
for n in range(1,5):
    c=sp.symbols(f'c0:{n+1}')
    phi=sp.expand(sp.prod([x-ck for ck in c]))
    if sp.expand(phi-sum((-1)**(n+1-k)*e(n+1-k,c)*x**k for k in range(n+2)))!=0: ok['C01']=False
    for i in range(n+1):
        rest=[c[k] for k in range(n+1) if k!=i]
        psi=sp.prod([x-ck for ck in rest])
        if sp.expand(psi-sum((-1)**(n-k)*e(n-k,rest)*x**k for k in range(n+1)))!=0: ok['C03']=False
        d24=sum(sp.prod([x-c[k] for k in range(n+1) if k not in (i,m)]) for m in range(n+1) if m!=i)
        if sp.expand(sp.diff(psi,x)-d24)!=0: ok['C04']=False
        d26=sum((-1)**(n-k)*k*e(n-k,rest)*x**(k-1) for k in range(n+1))
        if sp.expand(d26-d24)!=0: ok['C05']=False
print('symbolic n=1..4:',ok)
# C02: inverse Vandermonde, V[k][j]=c_j^k, exact rationals
for trial in range(30):
    n=random.randint(1,5); c=random.sample(range(-9,10),n+1); c=[R(v,random.randint(1,4)) for v in c]
    if len(set(c))<n+1: continue
    V=sp.Matrix(n+1,n+1,lambda k,j:c[j]**k)
    Vi=sp.Matrix(n+1,n+1,lambda i,j:(-1)**(n-j)*e(n-j,[c[l] for l in range(n+1) if l!=i])/sp.prod([c[i]-c[l] for l in range(n+1) if l!=i]))
    if Vi*V!=sp.eye(n+1): ok['C02']=False
print('C02 (2.3) Vi*V==I on 30 random exact instances:',ok['C02'])
# C06 / C07 : Lemma 2.1 stated vs proof version
def lhs(c,i,j):
    n=len(c)-1; rest=[c[l] for l in range(n+1) if l!=i]
    return sum((-1)**(n-k)*k*c[j]**(k-1)*e(n-k,rest) for k in range(1,n+1))
def stated(c,i,j):
    n=len(c)-1
    if i!=j: return sp.prod([c[j]-c[k] for k in range(n+1) if k!=j])
    return sum(sp.prod([c[j]-c[k] for k in range(n+1) if k not in (i,m)]) for m in range(n+1) if m!=i)
def proofv(c,i,j):
    n=len(c)-1
    if i!=j: return sp.prod([c[j]-c[k] for k in range(n+1) if k not in (i,j)])
    return stated(c,i,j)
c=[0,2]; print('C06 witness n=1 c=(0,2), i=0,j=1: LHS=',lhs(c,0,1),' stated RHS=',stated(c,0,1),' proof RHS=',proofv(c,0,1))
c=[0,1,3]; print('C06 witness n=2 c=(0,1,3), i=0,j=1: LHS=',lhs(c,0,1),' stated RHS=',stated(c,0,1),' proof RHS=',proofv(c,0,1))
bad=0;good=0
for trial in range(50):
    n=random.randint(1,5); c=[R(v) for v in random.sample(range(-9,10),n+1)]
    for i in range(n+1):
        for j in range(n+1):
            if lhs(c,i,j)!=proofv(c,i,j): ok['C07']=False
            if i!=j:
                if lhs(c,i,j)!=stated(c,i,j): bad+=1
                else: good+=1
print('C07 proof version holds on all random instances:',ok['C07'])
print('C06 stated i!=j case: mismatches',bad,'matches',good,'(matches only when c_j-c_i=1)')
