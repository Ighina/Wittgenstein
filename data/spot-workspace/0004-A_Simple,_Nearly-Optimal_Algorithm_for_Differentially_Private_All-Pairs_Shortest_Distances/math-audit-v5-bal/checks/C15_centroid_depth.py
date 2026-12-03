# Simulate the Appendix-A recursion of Lemma 3.2 on rooted trees: z* = deepest vertex whose rooted
# subtree has > n/2 vertices; children subtrees T_i (i>=1); T_0 = V minus children subtrees (contains z, z*).
# Measure (a) max |T_0| vs n/2, (b) number of release levels vs log2 n and ln n,
# (c) max over edges of the number of levels at which the edge lies on a released path.
import math, random, itertools
def subtree_sizes(adj, root, verts):
    par={root:None}; order=[root]
    for x in order:
        for y in adj[x]:
            if y in verts and y not in par: par[y]=x; order.append(y)
    size={x:1 for x in order}
    for x in reversed(order):
        if par[x] is not None: size[par[x]]+=size[x]
    return par,size,order
def path(par,a,b):  # b ancestor of a
    e=[]
    while a!=b: e.append(frozenset((a,par[a]))); a=par[a]
    return e
def run(adj, root, verts, level, use, levels):
    n=len(verts)
    if n==1: return
    levels[0]=max(levels[0],level)
    par,size,order=subtree_sizes(adj,root,verts)
    zs=[x for x in order if size[x]>n/2]; zstar=max(zs,key=lambda x:order.index(x))
    kids=[y for y in adj[zstar] if y in verts and par.get(y)==zstar]
    for e in path(par,zstar,root)+[frozenset((zstar,k)) for k in kids]:
        use.setdefault(e,[]).append(level)
    kidsets=[]
    for k in kids:
        _,_,o=subtree_sizes({x:[y for y in adj[x] if y!=zstar] for x in adj},k,verts); kidsets.append(set(o))
    V0=verts-set().union(*kidsets) if kidsets else set(verts)
    run.maxT0=max(run.maxT0,len(V0)/n) if n>1 else run.maxT0
    if len(V0)<n: run(adj,root,V0,level+1,use,levels)
    for k,S in zip(kids,kidsets): run(adj,k,S,level+1,use,levels)
run.maxT0=0
def test(adj,root):
    n=len(adj); use={}; levels=[0]; run(adj,root,set(adj),1,use,levels)
    mult=max(len(v) for v in use.values())
    return levels[0], mult
# n=3 path rooted at an end
adj={0:[1],1:[0,2],2:[1]}
print("n=3 path z-a-b rooted at z: levels, max levels per edge =",test(adj,0),
      " log2(3)=%.3f ln(3)=%.3f"%(math.log2(3),math.log(3)))
run.maxT0=0; worst=0
random.seed(1)
for n in range(2,40):
    for _ in range(60):
        adj={i:[] for i in range(n)}
        for i in range(1,n): p=random.randrange(i); adj[i].append(p); adj[p].append(i)
        L,m=test(adj,random.randrange(n))
        worst=max(worst,m/math.log2(n))
print("max over random trees of (levels an edge is released)/log2 n =",round(worst,3))
print("max |T_0|/n observed =",run.maxT0)
