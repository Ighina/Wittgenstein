# Counterexample to "G[J_s ∪ J_t ∪ J_m] is a linear forest" (l. 96).
# k=3, I_s={a,c,e}, I_t={b,d,f}. X-pairs {a,b},{c,d},{e,f}: each C_Y={u_i,u_i'} (2 common nbrs),
# so N^Int = {} and these pairs are in P^1 for I_s; J_s includes all of C_Y (no stopping possible).
# u1,u2,u3 form a triangle. Pair {a,c} (P^2 for I_s) gets 7 common nbrs -> P_Big, J_m exists.
import networkx as nx, itertools
G = nx.Graph()
X = ['a','b','c','d','e','f']; Is={'a','c','e'}; It={'b','d','f'}
G.add_nodes_from(X)
for (y1,y2),i in zip([('a','b'),('c','d'),('e','f')],[1,2,3]):
    for u in (f'u{i}', f"u{i}'"):
        G.add_edge(u,y1); G.add_edge(u,y2)
G.add_edges_from([('u1','u2'),('u2','u3'),('u1','u3')])
for j in range(7):
    G.add_edge(f'w{j}','a'); G.add_edge(f'w{j}','c')
print("planar:", nx.check_planarity(G)[0])
print("I_s indep:", not any(G.has_edge(p,q) for p,q in itertools.combinations(Is,2)),
      "I_t indep:", not any(G.has_edge(p,q) for p,q in itertools.combinations(It,2)))
C = {}
for v in G:
    Y = frozenset(set(G[v]) & set(X)); C.setdefault(Y, set()).add(v)
for Y,S in C.items():
    if len(Y)==2: print(sorted(Y), sorted(S), "|Y∩I_s|=", len(Y & Is))
J_s_part = {'u1',"u1'",'u2',"u2'",'u3',"u3'"}   # all of C_Y for the three P^1 pairs
H = G.subgraph(J_s_part)
print("cycle in G[J_s-part]:", nx.find_cycle(H))
print("is forest:", nx.is_forest(H))
