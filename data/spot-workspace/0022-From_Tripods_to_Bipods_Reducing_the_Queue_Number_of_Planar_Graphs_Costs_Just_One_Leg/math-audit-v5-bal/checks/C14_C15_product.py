# Brute check of Lemma 3.7 construction: map v in B_x ∩ L_i -> (j, p_i, x)
import itertools, random
import networkx as nx
def strong(G1,G2):
    P=nx.Graph(); P.add_nodes_from(itertools.product(G1.nodes,G2.nodes))
    for a,b in itertools.combinations(P.nodes,2):
        ok1 = a[0]==b[0] or G1.has_edge(a[0],b[0]); ok2 = a[1]==b[1] or G2.has_edge(a[1],b[1])
        if ok1 and ok2: P.add_edge(a,b)
    return P
def check(G,r,bag,H,ell,npath):
    L={v:nx.shortest_path_length(G,r,v) for v in G}
    d=max(L.values())
    K=nx.complete_graph(ell); Pp=nx.path_graph(npath)
    if any(L[v]>=npath for v in G): return "layer index out of path (d=%d, |P|=%d)"%(d,npath)
    idx={}; cnt={}
    for v in G:
        k=(bag[v],L[v]); idx[v]=cnt.get(k,0); cnt[k]=idx[v]+1
        if idx[v]>=ell: return "width violated"
    phi={v:((idx[v],L[v]),bag[v]) for v in G}
    for u,v in G.edges:
        a,b=phi[u],phi[v]
        if not (( (a[0][0]==b[0][0] or True) and abs(a[0][1]-b[0][1])<=1) and (a[1]==b[1] or H.has_edge(a[1],b[1]))):
            return "edge not in product"
        if a==b: return "not injective"
    return "OK"
random.seed(1); bad=0
for t in range(3000):
    n=random.randint(1,8); G=nx.gnp_random_graph(n,0.4,seed=t)
    if not nx.is_connected(G): continue
    m=random.randint(1,n); bag={v:random.randrange(m) for v in G}
    H=nx.Graph(); H.add_nodes_from(range(m))
    ok=True
    for u,v in G.edges:
        if bag[u]!=bag[v]: H.add_edge(bag[u],bag[v])
    L={v:nx.shortest_path_length(G,0,v) for v in G}
    ell=max([sum(1 for v in G if bag[v]==x and L[v]==i) for x in range(m) for i in range(n)])
    d=max(L.values())
    res=check(G,0,bag,H,ell,d+1)
    if res!="OK": bad+=1; print("FAIL with |P|=d+1",res)
print("Lemma 3.7 map with |P| = d+1: failures =",bad)
G=nx.Graph(); G.add_node(0)
print("single vertex, |P|=d=0 as in proof's P=(p_1..p_d):", check(G,0,{0:0},nx.Graph([(0,0)]) if False else nx.empty_graph(1),1,0))
G=nx.path_graph(3)
print("path 0-1-2 rooted at 0 (d=2), |P|=d=2:", check(G,0,{0:0,1:0,2:0},nx.empty_graph(1),1,2))
