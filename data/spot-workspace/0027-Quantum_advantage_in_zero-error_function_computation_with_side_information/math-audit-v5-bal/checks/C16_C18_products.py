# C16-C18: (i) G<=H => any rep of G is a rep of H; (ii) strong <= OR edge-wise;
# (iii) tensor of reps of G,H is a rep of strong product. Random small graphs, exhaustive pair checks.
import itertools, random, numpy as np
random.seed(1); rng=np.random.default_rng(1)
def rgraph(n,p): return {frozenset(e) for e in itertools.combinations(range(n),2) if random.random()<p}
def strong(G,H,n,m):
    V=list(itertools.product(range(n),range(m))); E=set()
    for a,b in itertools.combinations(V,2):
        c1=a[0]==b[0] or frozenset((a[0],b[0])) in G; c2=a[1]==b[1] or frozenset((a[1],b[1])) in H
        if c1 and c2: E.add(frozenset((a,b)))
    return V,E
def orp(G,H,n,m):
    V=list(itertools.product(range(n),range(m))); E=set()
    for a,b in itertools.combinations(V,2):
        if frozenset((a[0],b[0])) in G or frozenset((a[1],b[1])) in H: E.add(frozenset((a,b)))
    return V,E
def clique_cover_rep(G,n):
    # rep of G (non-adjacent => orthogonal) from a proper colouring of complement: colour class = clique of G
    comp={frozenset(e) for e in itertools.combinations(range(n),2)}-G
    for k in range(1,n+1):
        for col in itertools.product(range(k),repeat=n):
            if all(col[u]!=col[v] for u,v in map(tuple,comp)):
                # random phases to make it non-trivial
                return [np.eye(k)[col[v]]*np.exp(1j*rng.uniform(0,6.3)) for v in range(n)]
def isrep(V,E,phi):
    return all(abs(np.vdot(phi[a],phi[b]))<1e-10 for a,b in itertools.combinations(V,2) if frozenset((a,b)) not in E)
bad=0
for t in range(200):
    n,m=random.randint(1,4),random.randint(1,4)
    G,H=rgraph(n,.5),rgraph(m,.5)
    V,ES=strong(G,H,n,m); _,EO=orp(G,H,n,m)
    if not ES<=EO: bad+=1; print("strong not subset OR",G,H)
    pg,ph=clique_cover_rep(G,n),clique_cover_rep(H,m)
    phi={(a,b):np.kron(pg[a],ph[b]) for a,b in V}
    if not isrep(V,ES,phi): bad+=1; print("tensor fails strong",G,H)
    if not isrep(V,EO,phi): bad+=1; print("tensor fails OR (Prop6)",G,H)
print("violations:",bad)
