# Lemma 5.1: quadrangulated plane G, r on outer face -> simple triangulated supergraph G*=(V,E u E_T)
# with every edge of E_T intra-layer w.r.t. BFS layering of G* (which equals that of G, see note).
from itertools import combinations
from collections import deque
def bfs(adj,r):
    d={r:0};q=deque([r])
    while q:
        u=q.popleft()
        for w in adj[u]:
            if w not in d: d[w]=d[u]+1;q.append(w)
    return d
def check(name,V,E,faces,r,outer):
    adj={v:set() for v in V}
    for u,v in E: adj[u].add(v);adj[v].add(u)
    assert all(len(f)==4 for f in faces) and r in outer
    # Euler: V-E+F=2
    assert len(V)-len(E)+len(faces)==2
    d=bfs(adj,r)
    intra_nonedges=[(u,v) for u,v in combinations(V,2) if d[u]==d[v] and v not in adj[u]]
    need=3*len(V)-6-len(E)
    print(name,"layers",d)
    print("  edges needed for a simple triangulation:",need,"; intra-layer non-adjacent pairs:",intra_nonedges)
    print("  per-face intra-layer diagonals:",[[ (f[i],f[i+2]) for i in (0,1) if d[f[i]]==d[f[i+2]]] for f in faces])
    print("  Lemma 5.1 (simple G*) possible?",len(intra_nonedges)>=need)
# C4
check("C4",[1,2,3,4],[(1,2),(2,3),(3,4),(4,1)],[(1,2,3,4),(1,2,3,4)],1,(1,2,3,4))
# K_{2,3}: a,b | c1,c2,c3 ; faces (a,ci,b,c_{i+1})
V=['a','b','c1','c2','c3'];E=[(x,c) for x in 'ab' for c in ['c1','c2','c3']]
F=[('a','c1','b','c2'),('a','c2','b','c3'),('a','c3','b','c1')]
check("K23 r=c1",V,E,F,'c1',F[2])
check("K23 r=a",V,E,F,'a',F[2])
