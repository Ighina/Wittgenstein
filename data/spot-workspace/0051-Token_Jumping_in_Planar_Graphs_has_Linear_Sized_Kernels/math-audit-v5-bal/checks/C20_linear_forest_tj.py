# Claim 5: in every linear forest, all independent sets of size k are TJ-connected,
# with distance <= 2k. Exhaustive over all linear forests (multisets of path orders) with n <= 11.
import itertools
from collections import deque

def partitions(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0:
        yield []
        return
    for p in range(min(n, maxp), 0, -1):
        for rest in partitions(n - p, p):
            yield [p] + rest

def build(parts):
    adj = {}
    v = 0
    for p in parts:
        for i in range(p):
            adj[v + i] = set()
            if i > 0:
                adj[v + i].add(v + i - 1); adj[v + i - 1].add(v + i)
        v += p
    return v, adj

worst_ratio = 0; bad = []
for n in range(1, 12):
    for parts in partitions(n):
        N, adj = build(parts)
        for k in range(1, N + 1):
            sets = [frozenset(s) for s in itertools.combinations(range(N), k)
                    if all(b not in adj[a] for a, b in itertools.combinations(s, 2))]
            if not sets: break
            S = set(sets)
            def nbrs(I):
                for u in I:
                    rest = I - {u}
                    for w in range(N):
                        if w in I: continue
                        if all(x not in adj[w] for x in rest):
                            yield rest | {w}
            # BFS from each set (eccentricity); small sizes only
            diam = 0
            for src in sets:
                dist = {src: 0}; dq = deque([src])
                while dq:
                    I = dq.popleft()
                    for J in nbrs(I):
                        if J not in dist:
                            dist[J] = dist[I] + 1; dq.append(J)
                if len(dist) != len(sets):
                    bad.append((parts, k, 'disconnected')); break
                diam = max(diam, max(dist.values()))
            if diam > 2 * k: bad.append((parts, k, diam))
            if diam > k: worst_ratio = max(worst_ratio, diam / k)
print("violations:", bad[:10], "count", len(bad))
print("max diam/k over instances with diam>k:", worst_ratio)
