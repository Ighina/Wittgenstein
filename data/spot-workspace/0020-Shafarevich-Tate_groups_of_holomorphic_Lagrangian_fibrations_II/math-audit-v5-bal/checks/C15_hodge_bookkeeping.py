# Brute-force check of the bookkeeping in Thm 2.1.16 Steps 1-2:
# a(j,i)=h^j(R^i) in N, 0<=i,j<=n; sum_{i+j=k} a(j,i) = 1 (k even <=2n), 0 (k odd);
# a(i,i)!=0 for all i<=n  ==>  a(j,i)=delta_{ij}.
import itertools
def check(n, vmax):
    idx=[(j,i) for i in range(n+1) for j in range(n+1)]
    sols=0; bad=0
    for vals in itertools.product(range(vmax+1), repeat=len(idx)):
        a=dict(zip(idx,vals))
        ok=all(sum(a[(k-i,i)] for i in range(k+1) if k-i<=n and i<=n)==(1 if k%2==0 else 0) for k in range(2*n+1))
        if not ok: continue
        if not all(a[(i,i)]!=0 for i in range(n+1)): continue
        sols+=1
        if any(a[(j,i)]!=(1 if i==j else 0) for (j,i) in idx): bad+=1
    return sols,bad
for n,v in [(1,3),(2,2),(3,1)]:
    print("n=%d vmax=%d: hypotheses-satisfying=%d, conclusion fails=%d"%((n,v)+check(n,v)))
