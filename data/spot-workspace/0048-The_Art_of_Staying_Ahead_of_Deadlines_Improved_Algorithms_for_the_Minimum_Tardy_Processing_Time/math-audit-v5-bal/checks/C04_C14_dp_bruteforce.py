import itertools, random
random.seed(1)
def feasible_perm(J,p,d):
    # exists some order meeting all deadlines
    for perm in itertools.permutations(J):
        t=0;ok=True
        for j in perm:
            t+=p[j]
            if t>d[j]: ok=False;break
        if ok: return True
    return False
def edf_ok(J,p,d):
    t=0
    for j in sorted(J):  # jobs indexed in deadline order
        t+=p[j]
        if t>d[j]: return False
    return True
def lm(p,d,n):
    S=[{0}]
    for j in range(n):
        S.append({x for x in S[-1]|{y+p[j] for y in S[-1]} if x<=d[j]})
    return S
def new(p,d,n):
    S=[{0}];St=[None]
    for j in range(n):
        L={y for y in S[-1] if y+p[j]<=d[j]}
        T={y+p[j] for y in L}
        St.append(T);S.append(T|S[-1])
    return S,St
bad={'C04':0,'C05':0,'C06':0,'C07':0,'C08':0,'C12':0,'C13':0,'C14':0}
trials=0
for _ in range(4000):
    n=random.randint(1,6)
    p=[random.randint(0,5) for _ in range(n)]
    d=sorted(random.randint(0,12) for _ in range(n))
    trials+=1
    subsets=[J for r in range(n+1) for J in itertools.combinations(range(n),r)]
    for J in subsets:
        if feasible_perm(J,p,d)!=edf_ok(J,p,d): bad['C04']+=1
    S=lm(p,d,n)
    tot={sum(p[j] for j in J) for J in subsets if edf_ok(J,p,d)}
    if S[n]!=tot: bad['C05']+=1
    N,St=new(p,d,n)
    for j in range(1,n+1):
        if not S[j]<=set(range(d[j-1]+1)): bad['C06']+=1
        if not N[j]<=set(range(d[j-1]+1)): bad['C06']+=1
        # C07 split of S_{j-1} w.r.t. job j (0-based job j-1)
        Sp=S[j-1];pj,dj=p[j-1],d[j-1]
        L={x for x in Sp if x<=dj-pj}; R={x for x in Sp if dj-pj<x<=dj}
        if L|R!=Sp or L&R: bad['C07']+=1
    if any(N[j]!=S[j] for j in range(n+1)): bad['C08']+=1
    dmax=max(d)
    for x in range(dmax+1):
        if sum(1 for j in range(1,n+1) if x in St[j]-N[j-1])>1: bad['C12']+=1
    lhs=sum(len(St[j]-N[j-1]) for j in range(1,n+1))
    rhs=sum(sum(1 for j in range(1,n+1) if x in St[j]-N[j-1]) for x in range(dmax+1))
    if lhs!=rhs: bad['C13']+=1
    if lhs>dmax+1: bad['C14']+=1
print('trials',trials,'failures',bad)
# unsorted deadlines: does new == LM?
cnt=0
for _ in range(3000):
    n=random.randint(1,5);p=[random.randint(0,5) for _ in range(n)];d=[random.randint(0,12) for _ in range(n)]
    N,St=new(p,d,n);S=lm(p,d,n)
    if N[n]!=S[n]: cnt+=1
    lhs=sum(len(St[j]-N[j-1]) for j in range(1,n+1))
    assert lhs<=max(d)+1
print('unsorted: new!=LM in',cnt,'of 3000; Lemma3.2 bound still held for new sets')
