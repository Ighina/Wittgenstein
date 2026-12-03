import itertools, cmath, math
for M in range(1,9):
    P=[2*math.pi*k/M for k in range(M)]
    ok=True
    for a in range(M):
        for b in range(M):
            d=(2*math.pi*b/M-2*math.pi*a/M)%(2*math.pi)
            if not any(abs(d-p)<1e-9 or abs(d-p-2*math.pi)<1e-9 for p in P): ok=False
    # C18: every omega gives same discrete-time symbols; ranges for all-0 / all-1
    ok2=True
    for om in itertools.product([0,1],repeat=max(M-1,0)):
        Pw=[0]+[2*math.pi*k/M-2*math.pi*om[k-1] for k in range(1,M)]
        if any(abs(cmath.exp(1j*x)-cmath.exp(1j*y))>1e-9 for x,y in zip(Pw,P)): ok2=False
    P1=[0]+[2*math.pi*k/M-2*math.pi for k in range(1,M)]
    print(M,"diff-in-P",ok,"omega-invariant",ok2,"all0 range",(min(P),max(P)),"all1 range",(min(P1),max(P1)))
