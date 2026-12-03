import itertools, random
from math import comb
def subsets(S):
    for r in range(len(S)+1):
        for c in itertools.combinations(S,r): yield frozenset(c)
def e(E,A,B): return sum(1 for (u,v) in E if (u in A and v in B) or (u in B and v in A))
def run(n,E,parts):
    V=set(range(n)); bad=0; triples=set()
    for X0 in subsets(parts[0]):
        for X1 in subsets(parts[1]):
            for X2 in subsets(parts[2]):
                X=[X0,X1,X2]
                def w(i,j): return e(E,X[i],parts[i]-X[i])+e(E,X[i],parts[j]-X[j])+e(E,X[j],parts[i]-X[i])
                t=(w(0,1),w(1,2),w(2,0)); triples.add(t)
                XX=X0|X1|X2
                if sum(t)!=e(E,XX,V-XX): bad+=1
    return bad,len(triples)
random.seed(1); worst={}
for trial in range(300):
    n=random.randint(2,7); allE=list(itertools.combinations(range(n),2))
    E=random.sample(allE,random.randint(0,len(allE)))
    vs=list(range(n)); random.shuffle(vs)
    parts=[set(vs[i::3]) for i in range(3)]
    bad,T=run(n,E,parts); m=len(E)
    assert bad==0, (n,E,parts)
    worst[m]=max(worst.get(m,0),T)
print("C36 identity: 300 random instances, 0 failures")
for m in sorted(worst): print(f"m={m}: max realized triples={worst[m]}, m^3={m**3}, C(m+3,3)={comb(m+3,3)}, (m+1)^3={(m+1)**3}, ok={worst[m]<m**3}")
# explicit small witness: one edge inside V0
print("witness m=1, n=3, edge (0,1) in V0={0,1}, V1={2}, V2={}:", run(3,[(0,1)],[{0,1},{2},set()]))
print("witness m=1, n=3, parts {0},{1},{2}, edge (0,1):", run(3,[(0,1)],[{0},{1},{2}]))
