import itertools, random
def strong(VG,EG,VH,EH):
    V=[(a,b) for a in VG for b in VH]; E=set()
    for p,q in itertools.combinations(V,2):
        a=(p[0]==q[0] or frozenset((p[0],q[0])) in EG); b=(p[1]==q[1] or frozenset((p[1],q[1])) in EH)
        if a and b: E.add(frozenset((p,q)))
    return V,E
def orp(VG,EG,VH,EH):
    # paper Def. 3 (l.78-84), case by case
    V=[(a,b) for a in VG for b in VH]; E=set()
    for p,q in itertools.combinations(V,2):
        g=frozenset((p[0],q[0])) in EG; h=frozenset((p[1],q[1])) in EH
        if p[0]==q[0]: e=h
        elif p[1]==q[1]: e=g
        else: e=g or h
        if e: E.add(frozenset((p,q)))
    return V,E
def alpha(V,E):
    for k in range(len(V),-1,-1):
        for S in itertools.combinations(V,k):
            if all(frozenset(pq) not in E for pq in itertools.combinations(S,2)): return k
def chi(V,E):
    adj={v:set() for v in V}
    for e in E:
        a,b=tuple(e); adj[a].add(b); adj[b].add(a)
    def ok(k):
        col={}
        def bt(i):
            if i==len(V): return True
            v=V[i]
            for c in range(k):
                if all(col.get(u)!=c for u in adj[v]):
                    col[v]=c
                    if bt(i+1): return True
                    del col[v]
            return False
        return bt(0)
    for k in range(1,len(V)+1):
        if ok(k): return k
    return 0
def rand_graph(n,p=0.5):
    V=list(range(n)); return V,{frozenset(e) for e in itertools.combinations(V,2) if random.random()<p}
