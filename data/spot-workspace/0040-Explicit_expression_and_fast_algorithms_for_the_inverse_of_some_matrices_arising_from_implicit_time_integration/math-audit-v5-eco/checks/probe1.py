from sympy import *
import itertools
def W_true(c):
    n=len(c)-1
    V=Matrix(n+1,n+1,lambda k,j:c[j]**k)
    H=zeros(n+1,n+1)
    for i in range(1,n+1): H[i,i-1]=i
    return V.inv()*H*V
def W_paper(c):
    n=len(c)-1
    def P(j,ex=()):
        return prod([c[j]-c[k] for k in range(n+1) if k!=j and k not in ex])
    return Matrix(n+1,n+1,lambda i,j: (Rational(1)/(c[j]-c[i])*P(j)/P(i)) if i!=j else sum(Rational(1)/(c[i]-c[k]) for k in range(n+1) if k!=i))
for c in ([0,1,3],[0,2,5,7],[1,2,4,8,9],[0,1,2,3,4]):
    c=[Rational(x) for x in c]
    print(c, W_true(c)==W_paper(c), W_true(c)==W_paper(c).T)
# lemma 2.1 as stated vs proof
c=[Rational(x) for x in [0,1,3,4]];n=3
x=symbols('x')
for i in range(n+1):
  for j in range(n+1):
    psi=prod([x-c[k] for k in range(n+1) if k!=i])
    lhs=diff(psi,x).subs(x,c[j])
    stated=prod([c[j]-c[k] for k in range(n+1) if k!=j]) if i!=j else None
    proof=prod([c[j]-c[k] for k in range(n+1) if k not in(i,j)]) if i!=j else None
    if i!=j: print(i,j,lhs,stated,proof)
