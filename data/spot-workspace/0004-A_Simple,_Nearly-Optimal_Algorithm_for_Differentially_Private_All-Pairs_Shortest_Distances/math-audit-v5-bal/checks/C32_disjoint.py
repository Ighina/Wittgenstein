import random, itertools
import networkx as nx
random.seed(1); bad=0
for trial in range(300):
    n=random.randint(2,9); G=nx.gnp_random_graph(n,0.5,seed=trial)
    for u,v in G.edges: G[u][v]['w']=random.choice([1,1,2,3])
    if not nx.is_connected(G): continue
    d=dict(nx.all_pairs_dijkstra_path_length(G,weight='w'))
    for m in range(2,n+1):
        A=random.sample(range(n),m)
        C={w:{u for u in range(n) if d[w][u]<min(d[u][a] for a in A if a!=w)} for w in A}
        for w1,w2 in itertools.combinations(A,2):
            if C[w1]&C[w2]: bad+=1
print("intersecting cluster pairs:",bad)
