import sympy as sp, random
from sympy import Rational as R, Matrix, eye, zeros, diag
def setup(cs):  # cs = [c0=0,c1..cn]
    n=len(cs)-1
    V=Matrix(n+1,n+1,lambda i,j:cs[j]**i)
    H=Matrix(n+1,n+1,lambda i,j: i if j==i-1 else 0)
    F=Matrix(n+1,n+1,lambda i,j:1 if j==i+1 else 0)
    return n,V,H,F
def binom(cs,i):
    n=len(cs)-1
    num=sp.prod([cs[n]-cs[k] for k in range(n)])
    if i==n: return 1
    if i==0:
        return (-1)**n*num/sp.prod([cs[n-k]-cs[0] for k in range(n)])
    return num/((-1)**(n-i)*sp.prod([cs[i]-cs[k] for k in range(n+1) if k!=i]))
for cs in ([0,1,2],[0,1,2,3],[0,R(1,3),R(5,7),2,-1],[0,1,2,3,4,5]):
    cs=[sp.nsimplify(c) for c in cs]; n,V,H,F=setup(cs)
    c=cs[1:]; Cn=diag(*c); Dn=diag(*range(1,n+1))
    Vn=Matrix(n,n,lambda i,j:c[i]**j)
    Z=zeros(1,n)
    # C12
    M1=F*Matrix.vstack(Matrix.hstack(Matrix([[0]]),Z),Matrix.hstack(Matrix(n,1,lambda i,j:0),Cn))
    M2=F*Matrix.vstack(Matrix.hstack(Matrix([[0]]),Z),Matrix.hstack(Matrix(n,1,lambda i,j:0),Dn))
    print(n,"C12 H^T==F[0,C_n]:",H.T==M1," with D_n:",H.T==M2)
    # C11
    e1=Matrix(1,n,lambda i,j:1 if j==0 else 0)
    T=Matrix.vstack(Matrix.hstack(Matrix([[0]]),e1),Matrix.hstack(Matrix(n,1,lambda i,j:0),Vn))
    print(" C11",V.T*F==T)
    # C10
    A=Matrix(n,n,lambda i,j:sp.integrate(sp.interpolate([(c[k],1 if k==j else 0) for k in range(n)],sp.Symbol('t')),(sp.Symbol('t'),0,c[i])))
    print(" C10",A==Cn*Vn*Dn.inv()*Vn.inv())
    # C14
    W=V.inv()*H*V; Wn=W[1:,1:]
    Ainv=A.inv()
    print(" C14 Wn^T==A^-1",Wn.T==Ainv)
    # Thm 2.4 entries
    ok=True
    for i in range(1,n+1):
        for j in range(1,n+1):
            if i!=j:
                v=(-1)**(i-j)/(cs[i]-cs[j])*binom(cs,j)/binom(cs,i)
            else: v=sum(1/(cs[i]-cs[k]) for k in range(n+1) if k!=i)
            ok&= sp.simplify(v-Ainv[i-1,j-1])==0
    print(" C13 A^-1 formula",ok)
    e=Matrix([1]*n)
    r1=(Matrix(1,n,lambda i,j:1 if j==0 else 0)*Vn.inv()*Cn.inv())
    ok1=all(sp.simplify(r1[0,i-1]-(-1)**i/(-cs[i])*binom(cs,i)/binom(cs,0))==0 for i in range(1,n+1))
    r2=-Ainv*e
    ok2=all(sp.simplify(r2[i-1]-(-1)**i/cs[i]*binom(cs,0)/binom(cs,i))==0 for i in range(1,n+1))
    print(" C13 e1 row",ok1," -A^-1 e",ok2)
    # C15
    N=Dn*(Vn_i:=None) if False else None
    ci=list(range(1,n+1)); Vi=Matrix(n,n,lambda a,b:ci[a]**b); Ci=diag(*ci)
    Nn=Dn*(Vi*Dn*Vi.inv()*Dn.inv())*Dn.inv()+Dn.inv()
    Wt=Vi*Dn*Vi.inv()*Ci.inv()
    print(" C15 N==Wn^T(ci=i)",Nn==Wt, " N==inv(Wt)",Nn==Wt.inv())
    if n==2: print(Nn,Wt)
# C09
for n in range(0,8):
    for i in range(n+1):
        l=sum(R(1,i-k) for k in range(n+1) if k!=i); r=sum(R(1,p) for p in range(1,i+1))-sum(R(1,p) for p in range(1,n-i+1))
        assert l==r,(n,i)
print("C09 ok")
