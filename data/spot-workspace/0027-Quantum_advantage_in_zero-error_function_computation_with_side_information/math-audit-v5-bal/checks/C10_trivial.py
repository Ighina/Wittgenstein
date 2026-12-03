import itertools, random
def conf(X,Y,p,f,m):
    V=list(itertools.product(X,repeat=m)); E=set()
    for a,b in itertools.combinations(V,2):
        for y in itertools.product(Y,repeat=m):
            if all(p[(a[i],y[i])]>0 and p[(b[i],y[i])]>0 for i in range(m)) and any(f[(a[i],y[i])]!=f[(b[i],y[i])] for i in range(m)):
                E.add(frozenset((a,b)));break
    return V,E
random.seed(3); cnt={'edgeless':[0,0],'complete':[0,0]}
for t in range(3000):
    nx=random.randint(1,3);ny=random.randint(1,3);X=range(nx);Y=range(ny)
    p={(x,y):random.choice([0,1]) for x in X for y in Y}
    if not all(any(p[(x,y)] for y in Y) for x in X): continue  # Assumption 1
    f={(x,y):random.randint(0,1) for x in X for y in Y}
    V1,E1=conf(X,Y,p,f,1); n=len(V1)
    kind='edgeless' if not E1 else ('complete' if len(E1)==n*(n-1)//2 else None)
    if kind is None or n<2: continue
    for m in (2,):
        V,E=conf(X,Y,p,f,m); N=len(V)
        ok=(len(E)==0) if kind=='edgeless' else (len(E)==N*(N-1)//2)
        cnt[kind][0]+=1; cnt[kind][1]+= (not ok)
print("instances [tested, failures] m=2:",cnt)
