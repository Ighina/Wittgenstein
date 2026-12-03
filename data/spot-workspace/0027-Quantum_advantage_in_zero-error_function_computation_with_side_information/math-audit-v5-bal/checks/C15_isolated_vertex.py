# Thm 2(a) construction (l.385): X=V(G), Y=E(G), p(x,e)>0 iff x in e, f(x,y)=x.
# G: V={0,1,2}, E={{0,1}} (vertex 2 isolated). Compare G_f^(2) with G^{strong 2}.
import itertools
V=[0,1,2]; E=[frozenset({0,1})]
S={(x,e) for x in V for e in E if x in e}          # support of p; p(2,e)=0 for all e
f=lambda x,e: x
adj=lambda a,b: frozenset({a,b}) in E
print('Assumption 1 holds?', all(any((x,e) in S for e in E) for x in V))
m=2; VV=list(itertools.product(V,repeat=m))
Gm={frozenset({u,v}) for u,v in itertools.combinations(VV,2) for y in itertools.product(E,repeat=m)
    if all((u[i],y[i]) in S and (v[i],y[i]) in S for i in range(m)) and any(f(u[i],y[i])!=f(v[i],y[i]) for i in range(m))}
St={frozenset({u,v}) for u,v in itertools.combinations(VV,2) if all(u[i]==v[i] or adj(u[i],v[i]) for i in range(m))}
print('|E(G^(2))|=',len(Gm),' |E(G strong 2)|=',len(St))
print('in strong product but not in G^(2):',sorted(tuple(sorted(e)) for e in St-Gm))
# Edgeless G: Y=E(G) is empty -> no pmf on X x Y exists
print('Edgeless G=K1 or empty-edge graph: |Y|=0, so sum_{x,y} p = 0 != 1: no pmf')
