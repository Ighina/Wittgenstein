# C14: G[C_Y] need not be a linear forest. Bipyramid: cycle z1..zm, y',y'' adjacent to all z_i.
import networkx as nx
for m in [3,4,5,6]:
    G=nx.Graph(); Z=[f"z{i}" for i in range(1,m+1)]
    for i in range(m): G.add_edge(Z[i],Z[(i+1)%m])
    for z in Z: G.add_edge("y1",z); G.add_edge("y2",z)
    Is={"y1","y2"}; It=set(Is); X=Is|It; k=2
    assert not G.has_edge("y1","y2")  # Is independent
    CY=[v for v in G if set(G[v])&X=={"y1","y2"}]
    H=G.subgraph(CY)
    C1=[v for v in G if len(set(G[v])&X)<=1 and v not in X]
    print(f"m={m} planar={nx.check_planarity(G)[0]} C_Y={sorted(CY)} G[C_Y] acyclic={nx.is_forest(H)} maxdeg={max(d for _,d in H.degree())} |C1 minus X|={len(C1)}<4k={4*k}")
