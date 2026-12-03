# Random (f,p) instances satisfying Assumption 1: check Prop 5 inclusions (m=1..3) and Thm 1(a)/(b) at m=2,3
import itertools, random
random.seed(1)
def inst(nx,ny,nz,dens):
    while True:
        S={(x,y) for x in range(nx) for y in range(ny) if random.random()<dens}
        if all(any((x,y) in S for y in range(ny)) for x in range(nx)): break
    f={(x,y):random.randrange(nz) for x in range(nx) for y in range(ny)}
    return S,f
def Gm(nx,ny,S,f,m):
    V=list(itertools.product(range(nx),repeat=m)); E=set()
    for u,v in itertools.combinations(V,2):
        for y in itertools.product(range(ny),repeat=m):
            if all((u[i],y[i]) in S and (v[i],y[i]) in S for i in range(m)) and any(f[u[i],y[i]]!=f[v[i],y[i]] for i in range(m)):
                E.add(frozenset({u,v})); break
    return V,E
bad=0; cnt={'a':[0,0],'b':[0,0]}
for t in range(400):
    nx,ny,nz=random.choice([(3,2,2),(3,3,2),(4,3,3),(4,2,2)]); S,f=inst(nx,ny,nz,random.choice([.3,.5,.7]))
    V1,E1=Gm(nx,ny,S,f,1); G={frozenset({u[0],v[0]}) for u,v in map(tuple,E1)}
    adj=lambda a,b: frozenset({a,b}) in G
    ne=[(a,b) for a,b in itertools.combinations(range(nx),2) if not adj(a,b)]
    C1=lambda a,b: not any((a,y) in S and (b,y) in S for y in range(ny))
    allC1=all(C1(a,b) for a,b in ne); allC2=all(not C1(a,b) for a,b in ne)
    nontriv= 0<len(G)<len(list(itertools.combinations(range(nx),2)))
    eqS=True; eqO=True
    for m in (2,3) if nx<=3 else (2,):
        V,E=Gm(nx,ny,S,f,m)
        st={frozenset({u,v}) for u,v in itertools.combinations(V,2) if all(u[i]==v[i] or adj(u[i],v[i]) for i in range(m))}
        orr={frozenset({u,v}) for u,v in itertools.combinations(V,2) if any(adj(u[i],v[i]) for i in range(m))}
        if not (st<=E<=orr): bad+=1; print('Prop5 FAIL',S,f)
        eqS&= (E==st); eqO&=(E==orr)
    if nontriv:
        cnt['a'][0]+=1; cnt['b'][0]+=1
        if eqS!=allC1: bad+=1; print('Thm1a FAIL',S,f)
        if eqO!=allC2: bad+=1; print('Thm1b FAIL',S,f)
        cnt['a'][1]+=allC1; cnt['b'][1]+=allC2
print('failures',bad,'nontrivial instances',cnt)
