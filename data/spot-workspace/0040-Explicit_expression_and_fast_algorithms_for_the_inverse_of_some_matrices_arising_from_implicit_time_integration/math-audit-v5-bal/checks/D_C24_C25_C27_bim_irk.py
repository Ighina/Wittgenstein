# C24/C25/C27: compare IRK inverse, W_n^T, and the BIM matrix N of l.403 (exact arithmetic)
import sympy as sp
x=sp.symbols('x')
def W_full(c):
    n=len(c)-1
    H=sp.zeros(n+1)
    for i in range(1,n+1): H[i,i-1]=i
    V=sp.Matrix(n+1,n+1,lambda k,j:c[j]**k)
    return V.inv()*H*V
def A_irk(cs):  # a_ij = int_0^{c_i} l_j  (2.14)
    n=len(cs)
    A=sp.zeros(n)
    for j in range(n):
        lj=sp.prod([(x-cs[k])/(cs[j]-cs[k]) for k in range(n) if k!=j])
        for i in range(n): A[i,j]=sp.integrate(lj,(x,0,cs[i]))
    return sp.simplify(A)
for n in [1,2,3,4]:
    c=list(range(n+1)); cs=c[1:]
    W=W_full([sp.Integer(v) for v in c]); Wn=W[1:,1:]
    A=A_irk([sp.Integer(v) for v in cs])
    Dn=sp.diag(*range(1,n+1)); Vn=sp.Matrix(n,n,lambda i,k:cs[i]**k)
    Ainv=A.inv()
    N=Dn*(Vn*Dn*Vn.inv()*Dn.inv())*Dn.inv()+Dn.inv()
    print(f"n={n}: A^-1==W_n^T: {sp.simplify(Ainv-Wn.T)==sp.zeros(n)};  N==W_n^T: {sp.simplify(N-Wn.T)==sp.zeros(n)};  N==A^-1: {N==Ainv}")
    if n==2: print('  W_n^T=',Wn.T.tolist(),' N=',N.tolist(), ' A=',A.tolist())
# Gauss nodes (shifted Legendre zeros), c0=0 -> Theorem 2.4 / Remark 2
for n in [1,2,3]:
    p=sp.Poly(sp.diff(x**n*(x-1)**n,x,n),x)
    cs=sorted(sp.solve(p.as_expr(),x),key=lambda r:float(r))
    W=W_full([sp.Integer(0)]+cs); A=A_irk(cs)
    print(f"Gauss n={n}: max|A^-1 - W_n^T| =", max(abs(sp.N(e,30)) for e in (A.inv()-W[1:,1:].T)))
# unshifted Legendre zeros, odd n: contains 0 = c0
print("Legendre P3 zeros:", sp.solve(sp.legendre(3,x),x))
