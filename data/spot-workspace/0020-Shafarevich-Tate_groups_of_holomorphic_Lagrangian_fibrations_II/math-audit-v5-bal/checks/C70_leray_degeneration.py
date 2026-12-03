# E2^{p,q} = C if p==q (0<=p<=n) else 0. Check all differentials d_r : E^{p,q} -> E^{p+r,q-r+1}, r>=2, vanish,
# and total dims h^{0,k} = 1 for even k<=2n, 0 otherwise.
def E(p,q,n): return 1 if (p==q and 0<=p<=n) else 0
for n in range(1,8):
    bad=[(p,q,r) for p in range(0,n+1) for q in range(0,n+1) for r in range(2,2*n+2) if E(p,q,n) and E(p+r,q-r+1,n)]
    dims=[sum(E(p,k-p,n) for p in range(0,k+1)) for k in range(0,2*n+1)]
    print(n,"nonzero differentials:",bad,"h^{0,k}:",dims)
# C71: in Darboux coords sigma=sum dz_i^dw_i, sigma^n ^ sigma^n is a (4n,0)-form -> 0 on 2n-dim manifold,
# while sigma^n ^ conj(sigma)^n is n!^2 * (nonzero multiple of) the volume form.
import sympy as sp
from math import factorial
for n in range(1,4):
    # (4n,0)-form on complex dim 2n: degree in holomorphic dz's exceeds 2n -> zero
    print("n=%d: holomorphic degree of sigma^n sigma^n = %d > complex dim %d -> form is 0"%(n,4*n,2*n))
