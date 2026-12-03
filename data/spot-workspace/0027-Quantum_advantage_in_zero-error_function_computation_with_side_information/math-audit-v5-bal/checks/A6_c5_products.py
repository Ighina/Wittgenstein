"""Checks for C38/C40/C42/C44: C5 products, H_5^2(4), independence numbers, numerics."""
import itertools, math
import networkx as nx

Z5 = range(5)
def c5adj(a, b):  # C5 = Cay(Z5,{4}) symmetric: differences +-1
    return (a - b) % 5 in (1, 4)

V = list(itertools.product(Z5, Z5))
def strong(u, v):
    return u != v and all(u[i] == v[i] or c5adj(u[i], v[i]) for i in range(2))
def orp(u, v):
    return u != v and any(c5adj(u[i], v[i]) for i in range(2))
def inS(d):  # S = {x : x1 + x2 >= 4}, sum in N, entries 0..4
    return d[0] + d[1] >= 4
def H(u, v):
    if u == v: return False
    d1 = ((u[0]-v[0]) % 5, (u[1]-v[1]) % 5)
    d2 = ((v[0]-u[0]) % 5, (v[1]-u[1]) % 5)
    return inS(d1) or inS(d2)

def graph(adj):
    G = nx.Graph(); G.add_nodes_from(V)
    G.add_edges_from((u, v) for u, v in itertools.combinations(V, 2) if adj(u, v))
    return G
GS, GO, GH = graph(strong), graph(orp), graph(H)
print("edges strong, OR, H:", GS.number_of_edges(), GO.number_of_edges(), GH.number_of_edges())
print("E(OR) subset E(H):", set(map(frozenset, GO.edges())) <= set(map(frozenset, GH.edges())))
bad = [(u, v) for u, v in GH.edges() if not GO.has_edge(u, v)]
print("E(H) subset E(OR) [eq.(6) H <= C5 v C5]:", not bad, "; witness edge of H not in C5vC5:", bad[:1])
print("C5vC5 == C5xC5 (same vertex set, labelled):", set(map(frozenset, GO.edges())) == set(map(frozenset, GS.edges())))
print("C5vC5 isomorphic to C5xC5:", nx.is_isomorphic(GO, GS))
print("C5vC5 isomorphic to complement(C5xC5):", nx.is_isomorphic(GO, nx.complement(GS)))
# independence numbers
def alpha(G):
    return max(len(c) for c in nx.find_cliques(nx.complement(G)))
print("alpha(C5 v C5) =", alpha(GO), " alpha(C5 x C5) =", alpha(GS))
print("chi lower bound 25/alpha(OR) =", 25/alpha(GO), ">= (5/2)^2 =", 2.5**2)
# numerics for Prop 11
print("0.5*log2 5 =", 0.5*math.log2(5), " log2(5/2) =", math.log2(2.5))
for m in range(1, 9):
    lo, up = 5**(m/2), 3*5**((m-1)/2)
    print(m, "lo<=up:", lo <= up, " (1/m)log2 up =", round(math.log2(up)/m, 5))
# chi(C5 x C5) <= 5 via (i,j)->i+2j
print("coloring i+2j proper on C5xC5:", all((u[0]+2*u[1]) % 5 != (v[0]+2*v[1]) % 5 for u, v in GS.edges()))

# --- convention check for line 293: xi_paper(H) <= chi(complement H) ---
import numpy as np
Hc = nx.complement(GH)
def chrom(G, kmax=6):
    nodes = list(G.nodes())
    for k in range(1, kmax+1):
        col = {}
        def bt(i):
            if i == len(nodes): return True
            for c in range(k):
                if all(col.get(w) != c for w in G[nodes[i]]):
                    col[nodes[i]] = c
                    if bt(i+1): return True
                    del col[nodes[i]]
            return False
        if bt(0): return k, dict(col)
print("complement(H) edges:", Hc.number_of_edges(), " is Cartesian C5[]C5 (diff +-2 in one coord):",
      all(sorted([(u[0]-v[0]) % 5 in (2, 3) and u[1] == v[1], (u[1]-v[1]) % 5 in (2, 3) and u[0] == v[0]]) == [False, True] for u, v in Hc.edges()))
k, col = chrom(Hc)
print("chi(complement H) =", k)
# explicit paper-convention orthogonal representation of H in C^k: phi(v)=e_{col(v)}
E = np.eye(k)
ok = all(abs(E[col[u]] @ E[col[v]]) < 1e-12 for u, v in Hc.edges())  # non-adjacent in H => orthogonal
print("paper-convention orth. rep. of H in dim", k, "valid:", ok)
print("=> xi_paper(H) <=", k, "< 5 = theta(C5)^2 = theta(C5 v C5) <= xi_paper(C5 v C5); so 'xi(C5 v C5) <= xi(H)' fails in the paper's convention")
print("clique number of H (lower bound for standard xi(H)):", max(len(c) for c in nx.find_cliques(GH)))

# --- explicit 10-clique in H (standard-convention xi(H) >= omega(H)) ---
cl = max(nx.find_cliques(GH), key=len)
print("10-clique of H:", sorted(cl))
print("all pairs adjacent by the paper's definition of H:", all(H(u, v) for u, v in itertools.combinations(cl, 2)))
print("=> in the [21]/standard convention (adjacent => orthogonal) xi(H) >= 10, so xi_sym(H)=5 cannot hold for H as the paper defines it")
