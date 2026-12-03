# C11: |P| <= 3|X|. Literal reading (C_Y ranges over all of V(G), incl. X) vs reading C_Y subset of V minus X.
import networkx as nx, itertools
G=nx.Graph()
a=[f"a{i}" for i in range(4)]; b=[f"b{i}" for i in range(4)]
cyc=[a[0],b[0],a[1],b[1],a[2],b[2],a[3],b[3]]
for i in range(8): G.add_edge(cyc[i],cyc[(i+1)%8])          # G[X] = 8-cycle (bipartite a|b)
T=[(cyc[i],cyc[(i+1)%8]) for i in range(8)]+[(h,c) for h in ("h1","h2") for c in cyc]  # bipyramid triangulation on X
G.add_nodes_from(["h1","h2"])
for j,(u,v) in enumerate(T): G.add_edge(f"w{j}",u); G.add_edge(f"w{j}",v)   # subdivision vertex per T-edge
Is=set(a)|{"h1","h2"}; It=set(b)|{"h1","h2"}; k=len(Is); assert len(It)==k
for S in (Is,It): assert not any(G.has_edge(u,v) for u,v in itertools.combinations(S,2))
X=Is|It
print("planar:",nx.check_planarity(G)[0]," |X|=",len(X)," k=",k)
def P(V):
    pairs=set()
    for v in V:
        Y=frozenset(set(G[v])&X)
        if len(Y)==2: pairs.add(Y)
    return pairs
Plit=P(G.nodes); Pch=P([v for v in G if v not in X])
print("literal |P| =",len(Plit)," 3|X| =",3*len(X)," violates:",len(Plit)>3*len(X))
print("C_Y within V minus X: |P| =",len(Pch)," 3|X|-6 =",3*len(X)-6)
C1=[v for v in G if len(set(G[v])&X)<=1]; print("|C1| literal =",len(C1)," 4k =",4*k)
