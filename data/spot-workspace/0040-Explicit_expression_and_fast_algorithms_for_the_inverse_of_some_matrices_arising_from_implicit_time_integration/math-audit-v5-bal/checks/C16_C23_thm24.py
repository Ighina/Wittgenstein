# Exact checks of (2.15)-(2.19) and Theorem 2.4 (i)-(iii), C16-C23.
import sympy as sp, random
from sympy import Rational as R

def P(c,i): return sp.prod([c[i]-c[k] for k in range(len(c)) if k!=i])
def binom(c,i,n):
    Q=sp.prod([c[n]-c[k] for k in range(n)])
    if i==n: return sp.Integer(1)
    if i==0: return (-1)**n*Q/sp.prod([c[n-k]-c[0] for k in range(n)])   # (2.9)
    return Q/((-1)**(n-i)*P(c,i))                                         # (2.8)

def run(c):
    n=len(c)-1
    th=sp.Symbol('t')
    nodes=c[1:]
    # (2.14) A by integrating Lagrange polys
    def l(j):
        return sp.prod([(th-nodes[k])/(nodes[j]-nodes[k]) for k in range(n) if k!=j])
    A=sp.Matrix(n,n,lambda i,j: sp.integrate(l(j),(th,0,nodes[i])))
    # (2.15)
    ok15=all(sp.simplify(sum(A[i,j]*nodes[j]**(k-1) for j in range(n))-nodes[i]**k/k)==0 for i in range(n) for k in range(1,n+1))
    Cn=sp.diag(*nodes); Dn=sp.diag(*range(1,n+1)); Vn=sp.Matrix(n,n,lambda i,j: nodes[i]**j)
    ok16=sp.simplify(A-Cn*Vn*Dn.inv()*Vn.inv())==sp.zeros(n,n)
    V=sp.Matrix(n+1,n+1,lambda k,j:c[j]**k)
    H=sp.Matrix(n+1,n+1,lambda i,j: i if i==j+1 else 0)
    W=V.inv()*H*V
    X=Vn.inv()*Cn.inv(); e=sp.ones(n,1); e1=sp.zeros(n,1); e1[0]=1; z=sp.zeros(n,1)
    # (2.17)
    VT=V.T; blk=sp.BlockMatrix([[sp.Matrix([[1]]),z.T],[e,Cn*Vn]]).as_explicit()
    ok17a=VT==blk
    ok17b=VT.inv()==sp.BlockMatrix([[sp.Matrix([[1]]),z.T],[-X*e,X]]).as_explicit()
    F=sp.Matrix(n+1,n+1,lambda i,j:1 if j==i+1 else 0)
    ok18a=VT*F==sp.BlockMatrix([[sp.Matrix([[0]]),e1.T],[z,Vn]]).as_explicit()
    ok18b_C=H.T==F*sp.diag(0,*nodes)
    ok18b_D=H.T==F*sp.diag(0,*range(1,n+1))
    W19=sp.BlockMatrix([[-e1.T*Dn*X*e, e1.T*Dn*X],[-Vn*Dn*X*e, Vn*Dn*X]]).as_explicit()
    ok19=sp.simplify(W.T-W19)==sp.zeros(n+1,n+1)
    Ainv=A.inv()
    # Thm 2.4 (i)
    r1=e1.T*X
    i_lit=[sp.simplify(r1[0,i-1]-(-1)**i/(-c[i])*binom(c,i,n)/binom(c,0,n))==0 for i in range(1,n+1)]
    # (ii)
    v2=-Ainv*e
    ii_lit=[sp.simplify(v2[i-1]-(-1)**i/c[i]*binom(c,0,n)/binom(c,i,n))==0 for i in range(1,n+1)]
    # (iii)
    iii=all(sp.simplify(Ainv[i-1,j-1]-(sp.Integer(-1)**(i-j)/(c[i]-c[j])*binom(c,j,n)/binom(c,i,n) if i!=j else sum(1/(c[i]-c[k]) for k in range(n+1) if k!=i)))==0 for i in range(1,n+1) for j in range(1,n+1))
    ratio_i=[sp.simplify(r1[0,i-1]/((-1)**i/(-c[i])*binom(c,i,n)/binom(c,0,n))) for i in range(1,n+1)]
    print(f"n={n} c={c}: (2.15) {ok15} (2.16) {ok16} (2.17) {ok17a},{ok17b} (2.18a) {ok18a} H^T=F diag(0,C_n): {ok18b_C} H^T=F diag(0,D_n): {ok18b_D} (2.19) {ok19}")
    print(f"   Thm2.4(i) literal (2.9): {i_lit} true/claimed ratio {ratio_i}; (ii) {ii_lit}; (iii) {iii}; A^-1==W_n^T {sp.simplify(Ainv-W[1:,1:].T)==sp.zeros(n,n)}")

for c in [[0,R(1)],[0,R(1,3),R(1)],[0,R(1,2),R(2),R(5)],[0,R(1),R(2),R(3),R(4)],[0,R(-2),R(3,7),R(5),R(11,2)]]:
    run(c)
