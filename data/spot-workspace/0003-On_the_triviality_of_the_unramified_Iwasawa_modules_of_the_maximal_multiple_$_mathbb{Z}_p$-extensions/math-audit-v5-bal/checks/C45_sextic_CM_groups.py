# Lemma 4.1.1: Galois groups of closures of sextic CM fields = transitive subgroups H of C2 wr S3 (on 6 points,
# blocks {i, i+3}) containing the central involution j (complex conjugation of the CM closure), with core-free
# point stabiliser (automatic: faithful perm action). Also require stabiliser does not contain j (k not totally real; automatic since j fixes no point).
import itertools
from sympy.combinatorics import Permutation, PermutationGroup
from sympy.combinatorics.named_groups import SymmetricGroup
pts=6
# wreath product: points 0,1,2 and 3,4,5 with i <-> i+3 conjugate
gens=[Permutation([3,1,2,0,4,5]), Permutation([1,0,2,4,3,5]), Permutation([1,2,0,4,5,3])]
W=PermutationGroup(gens); print("order W =",W.order())
j=Permutation([3,4,5,0,1,2])
els=list(W.elements)
seen=set(); res={}
def key(G): return frozenset(tuple(g.array_form) for g in G.elements)
for r in (1,2,3):
    for comb in itertools.combinations(els,r):
        G=PermutationGroup(list(comb)+[j])
        if not G.is_transitive(): continue
        k=key(G)
        if k in seen: continue
        seen.add(k)
        o=G.order(); ab=G.is_abelian
        desc=(o,ab,G.is_cyclic, len(G.derived_subgroup().elements), sorted(g.order() for g in G.elements).count(2), sorted(g.order() for g in G.elements).count(4))
        res.setdefault(desc,0); res[desc]+=1
for d,n in sorted(res.items()):
    print("order %d abelian %s cyclic %s |G'|=%d #inv=%d #ord4=%d : %d subgroups"%(d+(n,)))
