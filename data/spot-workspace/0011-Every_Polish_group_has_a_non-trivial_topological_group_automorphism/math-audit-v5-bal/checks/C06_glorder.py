import itertools
from math import prod
def rank2(rows,n):
    rows=list(rows); r=0
    for c in range(n):
        p=next((i for i in range(r,len(rows)) if rows[i]>>c&1),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i]>>c&1: rows[i]^=rows[r]
        r+=1
    return r
for n in range(0,5):
    cnt=sum(1 for M in itertools.product(range(2**n),repeat=n) if rank2(M,n)==n)
    f=prod(2**n-2**i for i in range(n))
    print(n,cnt,f,cnt==f)
# C05/C16: every additive bijection of Z2^n is linear; check n=2 Aut count = 6 by brute force over all bijections
n=2;N=4
auts=0
for p in itertools.permutations(range(N)):
    if all(p[a^b]==p[a]^p[b] for a in range(N) for b in range(N)): auts+=1
print("Aut(Z2^2) via bijections:",auts)
