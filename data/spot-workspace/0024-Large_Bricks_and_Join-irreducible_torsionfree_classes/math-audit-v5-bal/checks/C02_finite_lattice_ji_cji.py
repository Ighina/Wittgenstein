# Exhaustive: in every finite lattice with <=6 elements (up to labelled enumeration of posets),
# every join-irreducible element (l != bottom, l = x v y => l in {x,y}) is completely
# join-irreducible (l != sup{x : x < l}).
import itertools
def posets(n):
    pairs=[(i,j) for i in range(n) for j in range(n) if i<j]  # only i<j allowed => natural labelling
    for bits in itertools.product([0,1],repeat=len(pairs)):
        le=[[i==j for j in range(n)] for i in range(n)]
        for (i,j),b in zip(pairs,bits):
            if b: le[i][j]=True
        ok=all(not(le[i][j] and le[j][k]) or le[i][k] for i in range(n) for j in range(n) for k in range(n))
        if ok: yield le
def join(le,n,S):
    ubs=[u for u in range(n) if all(le[s][u] for s in S)]
    least=[u for u in ubs if all(le[u][v] for v in ubs)]
    return least[0] if least else None
tested=0;bad=0
for n in range(1,7):
    for le in posets(n):
        # lattice check
        if any(join(le,n,[a,b]) is None for a in range(n) for b in range(n)): continue
        if join(le,n,[]) is None: continue
        meets=all(any(all(le[l][a] and le[l][b] for _ in [0]) for l in range(n)) for a in range(n) for b in range(n))
        tested+=1
        bot=join(le,n,[])
        for l in range(n):
            ji = l!=bot and all(join(le,n,[x,y])!=l or l in (x,y) for x in range(n) for y in range(n))
            below=[x for x in range(n) if le[x][l] and x!=l]
            cji = join(le,n,below)!=l
            if ji and not cji: bad+=1; print("CE",le,l)
print("lattices tested (labelled, natural):",tested,"violations:",bad)
