# Prop 8 claims xi(G) <= chi(G) with xi = orthogonal rank in the paper's
# convention (distinct NON-adjacent vertices get orthogonal unit vectors).
# Counterexample: edgeless graph on n vertices.
import itertools, numpy as np
def chi(n, edges):
    for k in range(1, n+1):
        for col in itertools.product(range(k), repeat=n):
            if all(col[u]!=col[v] for u,v in edges): return k
def is_rep(vecs, n, edges):
    E=set(map(frozenset,edges))
    ok=all(abs(np.linalg.norm(v)-1)<1e-12 for v in vecs)
    for u,v in itertools.combinations(range(n),2):
        if frozenset((u,v)) not in E and abs(np.vdot(vecs[u],vecs[v]))>1e-12: ok=False
    return ok
for n in [2,3]:
    edges=[]
    # in the paper's convention all n vectors must be pairwise orthogonal unit vectors
    # => they are linearly independent => dimension >= n; and e_1..e_n works, so xi = n
    I=np.eye(n)
    print(f"edgeless n={n}: chi={chi(n,edges)}, standard basis is rep in dim {n}: {is_rep(list(I),n,edges)}, "
          f"any rep is an orthonormal set of size {n} so xi={n} > chi")
# also: Lemma1+Lemma3+Prop8 would give alpha(G) <= chi(G); edgeless n=2: alpha=2, chi=1.
# complement-convention bound xi(G) <= chi(complement G) for C5 and edgeless:
c5=[(i,(i+1)%5) for i in range(5)]
print("chi(C5)=",chi(5,c5),"chi(compl edgeless n=2 = K2)=",chi(2,[(0,1)]))
