# All graphs on n=2,3 vertices (n=4 for m=2): (i) Thm 2(b) construction l.389-398 gives G^(m)=G^{OR m};
# (ii) repaired Thm 2(a) construction (Y = E(G) + one private symbol per isolated vertex) gives G^(m)=G^{strong m};
# (iii) paper's Thm 2(a) construction: count graphs where it fails (isolated vertex / no edges).
import itertools
def Gm(V,Y,S,f,m):
    VV=list(itertools.product(V,repeat=m))
    E={frozenset({u,v}) for u,v in itertools.combinations(VV,2) for y in itertools.product(Y,repeat=m)
       if all((u[i],y[i]) in S and (v[i],y[i]) in S for i in range(m)) and any(f(u[i],y[i])!=f(v[i],y[i]) for i in range(m))}
    return VV,E
res={'b_ok':0,'b_fail':0,'a_fix_ok':0,'a_fix_fail':0,'a_paper_fail':0,'a_paper_ok':0}
for n,ms in ((2,(1,2,3)),(3,(1,2,3)),(4,(1,2))):
    V=list(range(n)); pairs=[frozenset(p) for p in itertools.combinations(V,2)]
    for mask in range(1<<len(pairs)):
        E=[pairs[i] for i in range(len(pairs)) if mask>>i&1]; adj=lambda a,b: frozenset({a,b}) in E
        for m in ms:
            VV=list(itertools.product(V,repeat=m))
            st={frozenset({u,v}) for u,v in itertools.combinations(VV,2) if all(u[i]==v[i] or adj(u[i],v[i]) for i in range(m))}
            orr={frozenset({u,v}) for u,v in itertools.combinations(VV,2) if any(adj(u[i],v[i]) for i in range(m))}
            # (b)
            Y=pairs; S={(x,y) for x in V for y in Y if x in y}; g=lambda x,y: x if y in E else 'one'
            res['b_ok' if Gm(V,Y,S,g,m)[1]==orr else 'b_fail']+=1
            # (a) paper
            Y=list(E); S={(x,y) for x in V for y in Y if x in y}
            if not Y or any(not any((x,y) in S for y in Y) for x in V) or Gm(V,Y,S,lambda x,y:x,m)[1]!=st: res['a_paper_fail']+=1
            else: res['a_paper_ok']+=1
            iso=[x for x in V if not any(x in e for e in E)]
            Y=list(E)+[('priv',x) for x in iso]; S={(x,y) for x in V for y in Y if (y in E and x in y) or y==('priv',x)}
            res['a_fix_ok' if Gm(V,Y,S,lambda x,y:x,m)[1]==st else 'a_fix_fail']+=1
print(res)
