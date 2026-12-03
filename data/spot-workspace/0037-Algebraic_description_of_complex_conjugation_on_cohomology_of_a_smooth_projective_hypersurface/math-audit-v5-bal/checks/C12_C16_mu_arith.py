from fractions import Fraction as F
import sympy as sp
def mu(n,e): return F(e-1,e)*((e-1)**n+(-1)**(n+1))
def mu_euler(n,e):
    # chi of degree-e hypersurface in P^n (dim N=n-1): coefficient formula
    N=n-1
    chi=F((1-e)**(n+1)-1,e)+n+1
    # non-middle Betti: b_{2k}=1 for 0<=2k<=2N, 2k!=N
    nonmid=sum(1 for k in range(0,N+1) if 2*k!=N)
    bN=(chi-nonmid)*(-1)**N
    return bN-(1 if N%2==0 else 0)
bad=[]
for n in range(1,9):
    for e in range(1,9):
        if mu(n,e)!=mu_euler(n,e): bad.append((n,e))
print("C12 mismatches vs Euler-characteristic formula:",bad)
print("known: cubic curve",mu(2,3),"quartic K3",mu(3,4),"quadric surface",mu(3,2),"quintic 3fold",mu(4,5))
z=[(n,e,mu(n,e)) for n in range(1,9) for e in range(2,9) if mu(n,e)<=0]
print("C13 cases e>1 with mu<=0:",z)
print("C14 n even, e>1: mu odd or non-integer:",[(n,e) for n in range(2,12,2) for e in range(2,12) if mu(n,e).denominator!=1 or mu(n,e)%2!=0])
print("C14 n even, e=2:",[(n,mu(n,2)) for n in range(2,12,2)])
# C08
viol=[(e,n,r) for e in range(0,12) for n in range(0,12) for r in range(n,n+12) if not e*(r+1)-(n+1)>(n+1)*(e-2)]
print("C08 violations:",viol)
e,n,i=sp.symbols('e n i')
print("C16 identity:",sp.simplify((e-(n+1)+i*e)-(e*(i+1)-(n+1))))
# C15
import itertools
ok=True
for m in range(0,3):
    for h in itertools.product(range(4),repeat=m+1):
        hq=list(h)+list(reversed(h))  # h_q=h_{2m+1-q}
        if sum(hq)%2 or sum(hq[:m+1])!=sum(hq)//2: ok=False
print("C15 half-sum holds:",ok)
