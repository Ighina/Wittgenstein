# Claim 2 intermediate: "#{Y subseteq X : |Y|>=3, C_Y != empty} < 2|X|".
# Literal reading C_Y = {v in V(G): N(v) cap X = Y} (X vertices included).
# Witness: Q3 cube (bipartition = I_s, I_t, k=4) + in each of its 6 square faces
# a,b,c,d two outside vertices adjacent to {a,b,c} and {a,c,d}.
import networkx as nx
from itertools import combinations
Q = nx.hypercube_graph(3); Q = nx.convert_node_labels_to_integers(Q, label_attribute='bits')
bits = nx.get_node_attributes(Q, 'bits')
Is = [v for v in Q if sum(bits[v]) % 2 == 0]; It = [v for v in Q if sum(bits[v]) % 2 == 1]
G = Q.copy()
# faces of cube: fix one coordinate
faces = []
for c in range(3):
    for val in (0, 1):
        vs = [v for v in Q if bits[v][c] == val]
        # order cyclically
        a = vs[0]; cyc = [a]
        while len(cyc) < 4:
            nxt = [w for w in Q[cyc[-1]] if w in vs and w not in cyc][0]; cyc.append(nxt)
        faces.append(cyc)
nid = 8
for a, b, c, d in faces:
    for tri in ((a, b, c), (a, c, d)):
        G.add_edges_from((nid, x) for x in tri); nid += 1
print("planar:", nx.check_planarity(G)[0])
adj = {v: set(G[v]) for v in G}
assert all(not G.has_edge(u, v) for u, v in combinations(Is, 2))
assert all(not G.has_edge(u, v) for u, v in combinations(It, 2))
X = set(Is) | set(It); k = 4
Ys = {}
for v in G:
    Y = frozenset(adj[v] & X)
    if len(Y) >= 3: Ys.setdefault(Y, []).append(v)
C3 = sum(len(L) for L in Ys.values())
print("|X| =", len(X), " #Y(|Y|>=3, C_Y nonempty) =", len(Ys), " 2|X| =", 2*len(X))
print("max |C_Y| =", max(len(L) for L in Ys.values()), " |C_3| =", C3, " 8k =", 8*k)
print("#Y realised only by X-vertices:", sum(1 for L in Ys.values() if all(v in X for v in L)))
