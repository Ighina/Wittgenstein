# Random planar quasi-4-trees via CR1/CR2 on the canonical embedding; track faces; check tw<=4
import random, networkx as nx
from networkx.algorithms.approximation import treewidth_min_fill_in
random.seed(0); worst=0
for t in range(400):
    if random.random()<0.5: faces=[(0,1,2),(0,2,1)]; G=nx.cycle_graph(3)
    else: faces=[(0,1,2,3),(0,3,2,1)]; G=nx.cycle_graph(4)
    nxt=G.number_of_nodes(); inner=[faces[0]]  # outer face fixed
    for s in range(random.randint(1,25)):
        f=random.choice(inner); inner.remove(f); v=nxt; nxt+=1
        if len(f)==3:
            t1,t2,t3=f; G.add_edges_from([(v,t1),(v,t2)])
            if random.random()<0.5: G.add_edge(v,t3); inner+= [(t1,t2,v),(t2,t3,v),(t3,t1,v)]
            else: inner+=[(t1,t2,v),(t2,t3,t1,v)]
        else:
            q=list(f); r=random.randrange(4); q=q[r:]+q[:r]; q1,q2,q3,q4=q
            G.add_edges_from([(v,q1),(v,q3)]); a=random.random()<0.5; b=random.random()<0.5
            # faces: q1 q2 q3 v  and q3 q4 q1 v, split further by optional edges
            if a: inner+=[(q1,q2,v),(q2,q3,v)]; G.add_edge(v,q2)
            else: inner.append((q1,q2,q3,v))
            if b: inner+=[(q3,q4,v),(q4,q1,v)]; G.add_edge(v,q4)
            else: inner.append((q3,q4,q1,v))
    assert nx.check_planarity(G)[0]
    tw,_=treewidth_min_fill_in(G); worst=max(worst,tw)
print("max heuristic treewidth upper bound over 400 random planar quasi-4-trees:", worst)
