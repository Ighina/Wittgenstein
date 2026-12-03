import sympy as sp
l,k,n,x=sp.symbols('l k n x')
lhs = l*n*x + k*(n+x) + (k**2-k)/l
rhs = (k*n + (k**2-k)/l) + (l*n+k)*x
print("identity residual:", sp.simplify(lhs-rhs))
# hypothesis l | (k-1), l != 1 admits l = -1; then ln+k = 0 at n = k
def od(l,k,a,b):
    assert (k*k-k) % l == 0
    return l*a*b + k*(a+b) + (k*k-k)//l
for kk in [2,3,-4,7]:
    L=-1; assert (kk-1) % L == 0
    A=set(range(-50,51,1))  # syndetic in (Z,+) set (an interval stand-in), any nonempty A works
    img={od(L,kk,kk,a) for a in A}
    print(f"l=-1,k={kk}, n=k: n odot A =", img)
# general: ln+k = 0 forces l | k and l | k-1, so |l| = 1
sols=[(L,kk,nn) for L in range(-6,7) if L not in (0,1) for kk in range(-10,11) if (kk-1)%L==0 for nn in range(-20,21) if L*nn+kk==0]
print("all (l,k,n) with l|(k-1), l!=0,1, ln+k=0 in box: l values =", sorted({s[0] for s in sols}))
