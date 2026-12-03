# Finite discrete groups are Polish; every bijection is a homeomorphism of a discrete space.
# Check unique homogeneity: for all p,q exactly one homeomorphism h with h(p)=q.
from itertools import permutations
def uniquely_homogeneous(n):
    pts = range(n)
    perms = list(permutations(pts))
    return all(sum(1 for h in perms if h[p]==q)==1 for p in pts for q in pts)
for n in range(1,6):
    print(n, "uniquely homogeneous:", uniquely_homogeneous(n))
# Z/2 group: topological automorphisms of discrete Z/2 = group automorphisms
G=[0,1]
auts=[h for h in permutations(G) if all(h[(a+b)%2]==(h[a]+h[b])%2 for a in G for b in G)]
print("Aut(Z/2) =", auts)
