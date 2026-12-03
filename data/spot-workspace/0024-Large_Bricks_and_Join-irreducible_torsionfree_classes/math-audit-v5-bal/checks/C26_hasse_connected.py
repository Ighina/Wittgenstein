# Random finite directed posets (random DAG closure + top added) -> Hasse graph connected?
import random, itertools
random.seed(1); fails=0
for trial in range(3000):
    n=random.randint(1,8)
    rel={(i,j) for i in range(n) for j in range(i+1,n) if random.random()<0.3}
    # transitive closure
    ch=True
    while ch:
        ch=False
        for (a,b),(c,d) in itertools.product(list(rel),list(rel)):
            if b==c and (a,d) not in rel: rel.add((a,d)); ch=True
    # make directed: add top n (finite directed poset == has max)
    rel|={(i,n) for i in range(n)}; N=n+1
    cov=[(x,y) for (x,y) in rel if not any((x,z) in rel and (z,y) in rel for z in range(N))]
    adj={i:set() for i in range(N)}
    for x,y in cov: adj[x].add(y); adj[y].add(x)
    seen={0}; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]-seen: seen.add(v); st.append(v)
    if len(seen)!=N: fails+=1
print("trials 3000, disconnected Hasse graphs:",fails)
