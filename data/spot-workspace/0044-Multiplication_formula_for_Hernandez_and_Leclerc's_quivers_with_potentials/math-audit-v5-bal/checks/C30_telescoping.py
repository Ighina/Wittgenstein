# l.577: prod_{k: p_a < p_a + k*b_i <= p_b} Y_{i,p_a+k b_i}  =?=  z_{i,p_a}/z_{i,p_b}
# z_{i,r} = prod_{k>=0, r+k*b_ii<=0} Y_{i,r+k b_ii}, b_i = b_ii = 2 (simply-laced). Monomials as multisets.
from collections import Counter
def z(r): return Counter(r+2*k for k in range(0,1000) if r+2*k<=0)
def lhs(pa,pb,bi=2): return Counter(pa+k*bi for k in range(1,1000) if pa < pa+k*bi <= pb)
def ratio(pa,pb):
    A,B=z(pa),z(pb); assert all(A[x]>=B[x] for x in B); return A-B
bad=[]
for pb in range(-10,1,2):
    for pa in range(pb-10,pb+1,2):
        L,R=lhs(pa,pb),ratio(pa,pb)
        if L!=R: bad.append((pa,pb,sorted(L.elements()),sorted(R.elements())))
print("failures:",len(bad),"of",sum(1 for pb in range(-10,1,2) for pa in range(pb-10,pb+1,2)))
for b in bad[:4]: print("p_a=%d p_b=%d  LHS indices %s  RHS indices %s"%b)
# with b_i = 1 reading
print("b_i=1 reading, p_a=-2,p_b=0:",sorted(lhs(-2,0,1).elements()),"vs",sorted(ratio(-2,0).elements()))
