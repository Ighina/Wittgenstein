# Claim 1: planar G, I_s, I_t indep size k, |C_1| >= 4k  =>  I_t reachable from I_s.
# C_Y literal: over all v in V(G) (X vertices included).
import random, networkx as nx
from itertools import combinations
from tj_common import indep, reachable
def C1(n, adj, X):
    return [v for v in range(n) if len(adj[v] & X) <= 1]
tested = 0; bad = 0
# exhaustive k=1, n<=7 (all graphs are tested; planarity filtered)
for n in range(4, 8):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        if n == 7 and mask % 7: continue  # subsample n=7
        adj = [set() for _ in range(n)]
        E = []
        for i, (a, b) in enumerate(pairs):
            if mask >> i & 1: adj[a].add(b); adj[b].add(a); E.append((a, b))
        g = nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from(E)
        if not nx.check_planarity(g)[0]: continue
        for s in range(n):
            for t in range(n):
                X = {s, t}
                if len(C1(n, adj, X)) >= 4:
                    tested += 1
                    if not reachable(n, adj, [s], [t]): bad += 1; print("CE", n, E, s, t)
# random k=2,3
random.seed(1)
for trial in range(4000):
    n = random.randint(8, 13); k = random.choice([2, 2, 3])
    g = nx.gnm_random_graph(n, random.randint(n, 3*n-6), seed=random.randint(0, 10**9))
    if not nx.check_planarity(g)[0]: continue
    adj = [set(g[v]) for v in range(n)]
    ind = [S for S in combinations(range(n), k) if indep(adj, S)]
    if len(ind) < 2: continue
    for _ in range(5):
        Is, It = random.sample(ind, 2)
        if len(C1(n, adj, set(Is) | set(It))) >= 4*k:
            tested += 1
            if not reachable(n, adj, Is, It): bad += 1; print("CE", n, list(g.edges()), Is, It)
print("tested", tested, "failures", bad)
