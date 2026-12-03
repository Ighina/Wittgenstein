# C62 l.1081-1093: W = Gal(C/N) ~ Z_p^m, X = X(k~)_G submodule with trivial tau-action,
# W/X = Gal(k~/N) ~ Z_p^2 on which tau acts trivially (k~/k_cyc abelian).
# Paper claims a tau-stable complement H with W = H x X exists. Test mod p (p=3), m=3:
# W=F_p^3, X=<e1>, tau(e1)=e1, tau(e2)=e2+e1, tau(e3)=e3.  Enumerate all 2-dim complements.
import itertools
p=3
def tau(v): return ((v[0]+v[1])%p, v[1], v[2])
vecs=[v for v in itertools.product(range(p),repeat=3)]
def span(u,w):
    return {tuple((s*u[i]+t*w[i])%p for i in range(3)) for s in range(p) for t in range(p)}
subs=set()
for u,w in itertools.combinations(vecs,2):
    S=frozenset(span(u,w))
    if len(S)==p*p: subs.add(S)
comps=[S for S in subs if (1,0,0) not in S]   # complements of X=<e1>
stable=[S for S in comps if all(tau(v) in S for v in S)]
print("2-dim subspaces:",len(subs)," complements of X:",len(comps)," tau-stable complements:",len(stable))
# general fact: H tau-stable, H∩X=0 => (tau-1)H ⊂ H∩X = 0 => tau trivial on W=H+X
print("tau nontrivial on W:", any(tau(v)!=v for v in vecs))
