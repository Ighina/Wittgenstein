# Brute force: G has a 3l-clique iff aux graph (vertices = l-cliques, C1~C2 iff C1!=C2 and C1uC2 is a 2l-clique) has a triangle.
import itertools, random
def cliques(n,adj,s):
    return [frozenset(c) for c in itertools.combinations(range(n),s) if all(adj[a][b] for a,b in itertools.combinations(c,2))]
def isclique(adj,S): return all(adj[a][b] for a,b in itertools.combinations(S,2))
random.seed(1); bad=0; tested=0; pos=0
for trial in range(1500):
    n=random.randint(1,8); p=random.choice([0.4,0.6,0.8,0.95])
    adj=[[False]*n for _ in range(n)]
    for a,b in itertools.combinations(range(n),2):
        if random.random()<p: adj[a][b]=adj[b][a]=True
    for l in (1,2):
        V=cliques(n,adj,l)
        E=lambda C1,C2: C1!=C2 and len(C1|C2)==2*l and isclique(adj,C1|C2)
        tri=any(E(a,b) and E(a,c) and E(b,c) for a,b,c in itertools.combinations(V,3))
        has=len(cliques(n,adj,3*l))>0
        tested+=1; pos+=has
        if tri!=has: bad+=1; print("MISMATCH",n,l)
        # loose reading: C1uC2 merely a clique (any size)
print("tested",tested,"positives",pos,"mismatches",bad)
# loose reading counterexample: l=2, G = K3 on {0,1,2}: 2-cliques {0,1},{0,2},{1,2} pairwise unions = {0,1,2} clique of size 3 != 4
adj=[[i!=j for j in range(3)] for i in range(3)]
V=cliques(3,adj,2)
Eloose=lambda a,b: a!=b and isclique(adj,a|b)
print("loose reading l=2 on K3: aux triangle =",all(Eloose(a,b) for a,b in itertools.combinations(V,2)),"; K6 present =",len(cliques(3,adj,6))>0)
