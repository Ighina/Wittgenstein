# Diamond poset a<b<d, a<c<d (directed, has top d). Hasse graph = 4-cycle.
# Enumerate spanning trees, orient edges upward, test directedness of upward reachability.
import itertools
P=['a','b','c','d']; lt={('a','b'),('b','d'),('a','c'),('c','d'),('a','d')}
le=lambda x,y: x==y or (x,y) in lt
cover=[(x,y) for (x,y) in lt if not any((x,z) in lt and (z,y) in lt for z in P)]
print("Hasse edges:",cover)
def connected(E):
    adj={p:set() for p in P}
    for x,y in E: adj[x].add(y); adj[y].add(x)
    seen={'a'}; st=['a']
    while st:
        u=st.pop()
        for v in adj[u]:
            if v not in seen: seen.add(v); st.append(v)
    return len(seen)==len(P)
for E in itertools.combinations(cover,len(P)-1):
    if not connected(E): continue
    up={p:{p} for p in P}
    for _ in P:
        for x,y in E:
            for p in P:
                if x in up[p]: up[p].add(y)
    bad=[(x,y) for x,y in itertools.combinations(P,2) if not (up[x]&up[y])]
    print("tree",E,"directed" if not bad else f"NOT directed, no common upper vertex for {bad}")
