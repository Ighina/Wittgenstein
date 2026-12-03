# The deletion set (∪_{P_Big} N^Int(Y)) \ (J_m ∪ J_s ∪ J_t) (l. 78) can contain a vertex of I_s.
# k=2, I_s={a,x}, I_t={b,d}; x ~ b, x ~ d, so N(x)∩X={b,d}: x ∈ C_{b,d}.
# C_{b,d} = {c1,c2,x,c3,c4} (K_{2,5}); embedding with c1,c4 outer -> interior {c2,x,c3}, P_Big.
# C_{a,b} = {e1..e5} (K_{2,5}), outer e1,e5, interior {e2,e3,e4}; {a,b} in P^1 for I_s and I_t.
# Process {a,b} first for J_s and J_t: e1,e2,e3 -> independent {e2,e3} of size 2 -> stop.
# {b,d} ⊆ I_t is in P^1 for I_s (never reached) and P^2 for I_t: J_t would add c1,c4,c2,c3.
import networkx as nx, itertools
G = nx.Graph(); X=['a','x','b','d']; Is={'a','x'}; It={'b','d'}
G.add_nodes_from(X)
for i in range(1,6): G.add_edge(f'e{i}','a'); G.add_edge(f'e{i}','b')
for v in ['c1','c2','x','c3','c4']: G.add_edge(v,'b'); G.add_edge(v,'d')
print("planar:", nx.check_planarity(G)[0])
print("I_s indep:", not G.has_edge('a','x'), " I_t indep:", not G.has_edge('b','d'))
print("N(x)∩X =", sorted(set(G['x']) & set(X)))
Int_ab={'e2','e3','e4'}; Int_bd={'c2','x','c3'}
Js={'e1','e2','e3'}; Jt={'e1','e2','e3','c1','c4','c2','c3'}; Jm={'e2','e3'}
deleted=(Int_ab|Int_bd)-(Js|Jt|Jm)
print("deleted:", sorted(deleted), " I_s ⊆ V(G')?", Is.isdisjoint(deleted))
