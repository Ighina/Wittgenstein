# Tables I-III (decoded from manuscript images l.213/217/221); x,y in 1..5; None = '*' (p=0)
import itertools
S=None
T={'f':{1:[1,0,S,S,S],2:[S,1,0,S,S],3:[S,S,1,0,S],4:[S,S,S,1,0],5:[0,S,S,S,1]},
   'g':{1:[1,0,1,S,S],2:[S,1,0,1,S],3:[S,S,1,0,1],4:[1,S,S,1,0],5:[0,1,S,S,1]},
   'h':{1:[1,0,1,S,S],2:[S,1,0,S,S],3:[S,S,1,0,S],4:[S,S,S,1,0],5:[0,S,S,S,1]}}
X=range(1,6); Y=range(1,6)
C5={frozenset({i,i%5+1}) for i in X}
def fv(F,x,y): return F[y][x-1]
def G1(F):
    return {frozenset({a,b}) for a in X for b in X if a<b and any(fv(F,a,y) is not None and fv(F,b,y) is not None and fv(F,a,y)!=fv(F,b,y) for y in Y)}
def cls(F,a,b):
    com=[y for y in Y if fv(F,a,y) is not None and fv(F,b,y) is not None]
    return 'C1' if not com else 'C2'
def Gm(F,m):
    V=list(itertools.product(X,repeat=m)); E=set()
    for u,v in itertools.combinations(V,2):
        for y in itertools.product(Y,repeat=m):
            if all(fv(F,u[i],y[i]) is not None and fv(F,v[i],y[i]) is not None for i in range(m)) and any(fv(F,u[i],y[i])!=fv(F,v[i],y[i]) for i in range(m)):
                E.add(frozenset({u,v})); break
    return V,E
def adj(a,b): return frozenset({a,b}) in C5
def strong(V): return {frozenset({u,v}) for u,v in itertools.combinations(V,2) if all(u[i]==v[i] or adj(u[i],v[i]) for i in range(len(u)))}
def orp(V): return {frozenset({u,v}) for u,v in itertools.combinations(V,2) if any(adj(u[i],v[i]) for i in range(len(u)))}
for k,F in T.items():
    print(k,'G==C5:',G1(F)==C5, 'nonedge classes:',sorted({(a,b,cls(F,a,b)) for a in X for b in X if a<b and frozenset({a,b}) not in C5}))
    for m in (1,2):
        V,E=Gm(F,m); print('  m=%d |E|=%d ==strong:%s ==OR:%s'%(m,len(E),E==strong(V),E==orp(V)))
