# Counterexample to |V(G')| <= |X| + |C_1| + |J_s ∪ J_t ∪ J_m| + |C_3| (l. 92).
# k=2, I_s={a,c}, I_t={b,d}. Pair Y0={a,b}: 6 pairwise non-adjacent common nbrs e1..e6
# (K_{2,6}; embedding chosen with e1,e6 on the outer face -> interior e2..e5, P_Big).
# Pairs {a,d},{c,b},{c,d}: 3 common nbrs each (K_{2,3}; interior = 1 vertex, not P_Big).
# Y0 has one vertex in I_s and one in I_t, so it is in P^1 for both; process it first:
# include e1, e2, e3 -> {e2,e3} independent of size k=2 inside P^1 interiors -> STOP.
import networkx as nx
G = nx.Graph(); X=['a','b','c','d']; Is={'a','c'}; It={'b','d'}
G.add_nodes_from(X)
for i in range(1,7): G.add_edge(f'e{i}','a'); G.add_edge(f'e{i}','b')
others = {('a','d'):'p',('c','b'):'q',('c','d'):'r'}
for (y1,y2),t in others.items():
    for j in range(3): G.add_edge(f'{t}{j}',y1); G.add_edge(f'{t}{j}',y2)
print("planar:", nx.check_planarity(G)[0])
C = {}
for v in G:
    Y = frozenset(set(G[v]) & set(X)); C.setdefault(Y,set()).add(v)
C1 = set().union(*[S for Y,S in C.items() if len(Y)<=1])
C3 = set().union(*[S for Y,S in C.items() if len(Y)>=3] or [set()])
# interiors (outer vertices chosen: e1,e6 ; p0,p2 ; q0,q2 ; r0,r2)
Int = {frozenset('ab'):{'e2','e3','e4','e5'}, frozenset('ad'):{'p1'}, frozenset('bc'):{'q1'}, frozenset('cd'):{'r1'}}
Big = [Y for Y,S in Int.items() if any(not G.has_edge(u,v) for u in S for v in S if u!=v)]
print("P_Big:", [sorted(Y) for Y in Big])
Js = {'e1','e2','e3'}; Jt = {'e1','e2','e3'}; Jm = {'e2','e3'}
deleted = set().union(*[Int[Y] for Y in Big]) - (Jm|Js|Jt)
Vp = set(G) - deleted
lhs = len(Vp); rhs = len(X)+len(C1)+len(Js|Jt|Jm)+len(C3)
print("deleted:", sorted(deleted))
print("|V(G')| =", lhs, " RHS |X|+|C1|+|J|+|C3| =", len(X),'+',len(C1),'+',len(Js|Jt|Jm),'+',len(C3),'=', rhs)
print("retained C_2 vertices not in J_s∪J_t∪J_m:", sorted(Vp - set(X) - C1 - C3 - (Js|Jt|Jm)))
print("inequality holds:", lhs <= rhs)
