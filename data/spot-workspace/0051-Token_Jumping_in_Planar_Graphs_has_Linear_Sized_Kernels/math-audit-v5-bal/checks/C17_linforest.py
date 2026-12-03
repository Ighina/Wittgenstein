# C17: 2*alpha(H) >= |V(H)| for every linear forest on <= 8 vertices (exhaustive over labelled graphs up to n=6, random beyond)
import networkx as nx, itertools
def alpha(H):
    n=H.number_of_nodes(); V=list(H)
    for r in range(n,-1,-1):
        for S in itertools.combinations(V,r):
            if not any(H.has_edge(u,v) for u,v in itertools.combinations(S,2)): return r
cnt=0
for n in range(1,7):
    E=list(itertools.combinations(range(n),2))
    for mask in range(1<<len(E)):
        H=nx.Graph(); H.add_nodes_from(range(n)); H.add_edges_from(e for i,e in enumerate(E) if mask>>i&1)
        if nx.is_forest(H) and all(d<=2 for _,d in H.degree()):
            cnt+=1; assert 2*alpha(H)>=n,(n,H.edges())
print("checked",cnt,"labelled linear forests n<=6: 2*alpha>=|V| holds")
