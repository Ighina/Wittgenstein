from sympy import *
from probe1 import W_true
def binom_gen(c,i):  # eq 2.8, 2.9
    n=len(c)-1
    P=prod([c[n]-c[k] for k in range(n)])
    if i==n: return Integer(1)
    if i==0: return (-1)**n*P/prod([c[n-k]-c[0] for k in range(n)])
    return P/((-1)**(n-i)*prod([c[i]-c[k] for k in range(n+1) if k!=i]))
for c in ([0,1,3,4],[0,2,5,7,8]):
    c=[Rational(x) for x in c]; n=len(c)-1
    W=W_true(c)
    ok=all(simplify(W[i,j]-((-1)**(j-i)*binom_gen(c,i)/(c[j]-c[i])/binom_gen(c,j)))==0 for i in range(n+1) for j in range(n+1) if i!=j)
    print('thm2.2 binom form',ok)
    # IRK
    cn=c[1:]
    A=Matrix(n,n,lambda i,j: integrate(prod([(x-cn[k])/(cn[j]-cn[k]) for k in range(n) if k!=j]),(x,0,cn[i])) ) if False else None
    t=symbols('t')
    A=Matrix(n,n,lambda i,j: integrate(prod([(t-cn[k])/(cn[j]-cn[k]) for k in range(n) if k!=j]),(t,0,cn[i])))
    Wn=W[1:,1:]
    print('Wn^T == A^-1', simplify(Wn.T-A.inv())==zeros(n,n))
    print('full W^T block eq', )
# Cor 2.3
for n in (3,5):
    c=[Rational(i) for i in range(n+1)]; W=W_true(c)
    H=lambda m: sum(Rational(1,p) for p in range(1,m+1))
    ok=all(W[i,j]==((H(i)-H(n-i)) if i==j else (-1)**(j-i)*binomial(n,i)/(j-i)/binomial(n,j)) for i in range(n+1) for j in range(n+1))
    print('cor2.3',n,ok)
    # BIM: N formula  A^{-1} for c_i=i, i=1..n
    Dn=diag(*range(1,n+1)); Vn=Matrix(n,n,lambda i,j:(i+1)**j)
    Ainv=Wn=W[1:,1:].T
    N=Dn*(Vn*Dn*Vn.inv()*Dn.inv())*Dn.inv()+Dn.inv()
    Cn=diag(*range(1,n+1))
    print('Ainv==Vn Dn Vn^-1 Cn^-1', Ainv==Vn*Dn*Vn.inv()*Cn.inv(), ' N==Ainv', N==Ainv)
# (2.18) H^T = F [[0,0],[0,C_n]] vs D_n
c=[Rational(x) for x in [0,1,3,4]];n=3
F=Matrix(n+1,n+1,lambda i,j:1 if j==i+1 else 0)
H=Matrix(n+1,n+1,lambda i,j:i if j==i-1 else 0)
Cn=diag(*c[1:]);Dn=diag(*range(1,n+1))
def blk(M): 
    B=zeros(n+1,n+1); B[1:,1:]=M; return B
print('H^T=F blk(C)',H.T==F*blk(Cn),' H^T=F blk(D)',H.T==F*blk(Dn))
