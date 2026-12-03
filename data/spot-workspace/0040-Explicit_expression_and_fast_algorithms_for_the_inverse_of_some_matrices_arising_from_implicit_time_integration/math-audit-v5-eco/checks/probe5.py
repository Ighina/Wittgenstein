from sympy import *
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from probe1 import W_true
def B(c,i):  # eq 2.8 for all i (correct (2.9) = no (-1)^n)
    n=len(c)-1
    P=prod([c[n]-c[k] for k in range(n)])
    return P/((-1)**(n-i)*prod([c[i]-c[k] for k in range(n+1) if k!=i]))
for c in ([0,1,3,4],[0,2,5,7,8],[0,1,2,3]):
    c=[Rational(x) for x in c]; n=len(c)-1
    W=W_true(c)
    Vn=Matrix(n,n,lambda i,j:c[i+1]**j); Cn=diag(*c[1:]); Dn=diag(*range(1,n+1))
    Ainv=W[1:,1:].T
    e1=Matrix([[1]+[0]*(n-1)]); e=ones(n,1)
    r1=e1*Vn.inv()*Cn.inv()   # row
    r2=-Ainv*e
    t1=[(-1)**i/(-c[i])*B(c,i)/B(c,0) for i in range(1,n+1)]
    t1b=[(-1)**i/(-c[i])*B(c,0)/B(c,i) for i in range(1,n+1)]
    t2=[(-1)**i/c[i]*B(c,0)/B(c,i) for i in range(1,n+1)]
    t2b=[(-1)**i/c[i]*B(c,i)/B(c,0) for i in range(1,n+1)]
    print(c,'row',list(r1),t1,t1b)
    print(' -Ainv e',list(r2),t2,t2b)
    off=all(simplify(Ainv[i-1,j-1]-(Integer(-1))**(i-j)/(c[i]-c[j])*B(c,j)/B(c,i))==0 for i in range(1,n+1) for j in range(1,n+1) if i!=j)
    print(' offdiag B_j/B_i',off)
    # also check (2.15)/(2.14) A formula ok & Ainv diag
    print(' diag', all(Ainv[i-1,i-1]==sum(1/(c[i]-c[k]) for k in range(n+1) if k!=i) for i in range(1,n+1)))
# cor 2.3
for n in (3,4,5):
    c=[Rational(i) for i in range(n+1)]; W=W_true(c)
    Hm=lambda m: sum(Rational(1,p) for p in range(1,m+1))
    print('cor',n,all(W[i,j]==((Hm(i)-Hm(n-i)) if i==j else Integer(-1)**(j-i)*Rational(binomial(n,i),binomial(n,j)*(j-i))) for i in range(n+1) for j in range(n+1)))
# 2.9 sign check
for n in (2,3):
    c=[Rational(i) for i in range(n+1)]
    P=prod([c[n]-c[k] for k in range(n)])
    print('(2.9) i=0 value n=',n, (-1)**n*P/prod([c[n-k]-c[0] for k in range(n)]), 'binomial(n,0)=1')
