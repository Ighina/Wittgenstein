# C12: d(d-1)/2 <= N  <=>  d <= (1+sqrt(1+8N))/2 for integers d>=0, N>=0;
# and dim_Fp (wedge^2 A)/p = d(d-1)/2 for A = (+) Z/p^{e_i} (d summands).
import itertools, math
from sympy import sqrt, Rational, floor
bad=[]
for N in range(0,200):
    for d in range(0,60):
        lhs = d*(d-1)//2 <= N
        rhs = d <= (1+sqrt(1+8*N))/2
        if lhs != bool(rhs): bad.append((N,d))
print("equivalence failures:", bad[:5])
# wedge^2 of finite abelian p-group: summands Z/p^{min(e_i,e_j)} i<j ; mod p each contributes 1
for es in itertools.product(range(1,4), repeat=3):
    d=len(es); comps=[min(es[i],es[j]) for i in range(d) for j in range(i+1,d)]
    assert sum(1 for c in comps if c>=1)==d*(d-1)//2
print("wedge^2 mod p dimension = d(d-1)/2 for all tested exponent tuples")
# instances: imaginary quadratic (r1=0,r2=1,nu=0): N=0 -> d<=1 ; CM quartic N=1 -> d<=2 ; sextic N=2 -> d<=2
for (r1,r2,nu) in [(0,1,0),(0,2,0),(0,3,0),(0,4,0),(2,0,0),(0,1,1)]:
    N=r1+r2+nu-1; print((r1,r2,nu), "bound", float((1+math.sqrt(1+8*N))/2))
