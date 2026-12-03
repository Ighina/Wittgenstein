# Exhaustive: all graphs on n<=6 vertices, k<=3: if I_s, I_m independent size k and
# every vertex of I_m has <=1 neighbour in I_s then I_m reachable from I_s by TJ.
from itertools import combinations
from tj_common import indep, reachable
cnt = 0; bad = 0
for n in range(1, 7):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        adj = [set() for _ in range(n)]
        for i, (a, b) in enumerate(pairs):
            if mask >> i & 1: adj[a].add(b); adj[b].add(a)
        for k in range(1, 4):
            ind = [S for S in combinations(range(n), k) if indep(adj, S)]
            for Is in ind:
                for Im in ind:
                    if all(len(adj[w] & set(Is)) <= 1 for w in Im):
                        cnt += 1
                        if not reachable(n, adj, Is, Im):
                            bad += 1; print("CE", n, mask, Is, Im)
print("instances", cnt, "failures", bad)
