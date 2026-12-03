"""Counterexample to Case 2.1 (C19) / C15: BFS+ from s in A = N+(T) need not detect a triangle.

BFS+ is not defined in the manuscript text (pseudocode absent); Fig. 1(i) shows the rule:
a triangle {p(u),u,v} is detected when scanning u and finding a neighbour v on the same
level with the same BFS parent.  We also test more permissive O(1)-per-edge variants.

Graph G_k: triangle a,b,c; hubs h_a,h_b,h_c (h_t ~ t); spokes S_t (k each), spoke s in S_t
adjacent to t and to the two hubs h_u (u != t).  Adjacency lists sorted by vertex index:
hubs < spokes < a,b,c.  Only triangle is {a,b,c}.
"""
from collections import deque
from itertools import combinations
import math, random

def build(k):
    T = ['a', 'b', 'c']
    order = ['h_a', 'h_b', 'h_c'] + [f's_{t}{i}' for t in T for i in range(k)] + T
    idx = {v: i for i, v in enumerate(order)}
    E = set()
    def add(u, v): E.add(frozenset((u, v)))
    add('a', 'b'); add('a', 'c'); add('b', 'c')
    for t in T: add('h_' + t, t)
    for t in T:
        for i in range(k):
            s = f's_{t}{i}'
            add(s, t)
            for u in T:
                if u != t: add(s, 'h_' + u)
    adj = {v: [] for v in order}
    for e in E:
        u, v = tuple(e); adj[u].append(v); adj[v].append(u)
    for v in adj: adj[v].sort(key=idx.get)
    return order, adj, E

def triangles(order, adj):
    S = {v: set(adj[v]) for v in adj}
    return [t for t in combinations(order, 3) if t[1] in S[t[0]] and t[2] in S[t[0]] and t[2] in S[t[1]]]

def bfs_plus(adj, s, rule):
    E = {v: set(adj[v]) for v in adj}
    lvl = {s: 0}; par = {s: None}; q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in lvl:
                lvl[v] = lvl[u] + 1; par[v] = u; q.append(v)
            else:
                p = par[u]
                if rule == 'sibling' and lvl[v] == lvl[u] and par[v] == p and p is not None:
                    return (p, u, v)
                if rule == 'parent_adj_same_level' and lvl[v] == lvl[u] and p is not None and v in E[p]:
                    return (p, u, v)
                if rule == 'parent_adj_any' and p is not None and v != p and v in E[p]:
                    return (p, u, v)
                if rule == 'both_parents' and lvl[v] == lvl[u] and p is not None and (v in E[p] or u in E[par[v]]):
                    return (p, u, v)
    return None

for k in [3, 5, 20]:
    order, adj, E = build(k)
    n, m = len(order), len(E)
    x = int(round(m ** (1/3)))
    while (x + 1) ** 3 <= m: x += 1
    while x ** 3 > m: x -= 1
    tri = triangles(order, adj)
    T = ['a', 'b', 'c']
    A = set(T) | {w for t in T for w in adj[t]}
    degs = {t: len(adj[t]) for t in T}
    low_in_tri = [v for v in order if len(adj[v]) <= x and any(v in t for t in tri)]
    print(f"k={k} n={n} m={m} x={x} triangles={tri} deg(T)={degs} |A|={len(A)} lowdeg-vertices-in-a-triangle={low_in_tri}")
    for rule in ['sibling', 'parent_adj_same_level', 'parent_adj_any', 'both_parents']:
        good = sorted(s for s in A if bfs_plus(adj, s, rule))
        print(f"   rule={rule:22s} s in A detecting a triangle: {good}  ({len(good)}/{len(A)})")
    # failure probability of TRIANGLE-DETECTION-1 with sibling rule
    good = [s for s in order if bfs_plus(adj, s, 'sibling')]
    trials = math.ceil(70 * n / x)
    pfail = (1 - len(good) / n) ** trials
    print(f"   TD-1: trials={trials}, P(fail)=(1-{len(good)}/{n})^{trials} = {pfail:.3e}  (paper claims <= 1e-30)")

# asymptotic failure probability for large k (no simulation; good set = T by the above pattern)
for k in [10**3, 10**4, 10**6]:
    n = 3*k + 6; m = 9*k + 6; x = int(m ** (1/3))
    trials = math.ceil(70 * n / x)
    print(f"k={k}: n={n} x={x} P(fail) ~ {(1-3/n)**trials:.3e}")
