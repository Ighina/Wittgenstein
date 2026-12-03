# Branching Sp4 -> SL2 x SL2 via Weyl character (weights in eps-coordinates),
# plus Sigma_2 sign on the trivial summand via O(4)-zonal parity argument check on V_{1,1}.
from collections import Counter
from itertools import product
def sp4_char(a,b):
    # Freudenthal-free: Weyl character via alternating sum / Weyl denominator using Laurent polys
    # W(C2): signed permutations of (x,y). rho=(2,1)
    lam=(a+2,b+1)
    num=Counter()
    for perm in [(0,1),(1,0)]:
        for s in product([1,-1],repeat=2):
            v=[0,0]; v[0]=s[0]*lam[perm[0]]; v[1]=s[1]*lam[perm[1]]
            sign=(1 if perm==(0,1) else -1)*s[0]*s[1]
            num[tuple(v)]+=sign
    den=Counter()
    rho=(2,1)
    for perm in [(0,1),(1,0)]:
        for s in product([1,-1],repeat=2):
            v=[s[0]*rho[perm[0]],s[1]*rho[perm[1]]]
            den[tuple(v)]+=(1 if perm==(0,1) else -1)*s[0]*s[1]
    # polynomial division num/den in Z[x^±,y^±]
    num={k:v for k,v in num.items() if v}; den={k:v for k,v in den.items() if v}
    q=Counter()
    dlead=max(den)  # lex leading
    while num:
        nl=max(num); c=num[nl]//den[dlead]
        m=(nl[0]-dlead[0],nl[1]-dlead[1]); q[m]+=c
        for k,v in den.items():
            kk=(k[0]+m[0],k[1]+m[1]); num[kk]=num.get(kk,0)-c*v
            if num[kk]==0: del num[kk]
    return q
def branch(a,b):
    ch=Counter(sp4_char(a,b)); out=Counter()
    while ch:
        top=max((k for k,v in ch.items() if v and k[0]>=0 and k[1]>=0), key=lambda k:(k[0]+k[1],k))
        m=ch[top]; out[top]+=m
        for i in range(-top[0],top[0]+1,2):
            for j in range(-top[1],top[1]+1,2):
                ch[(i,j)]-=m
                if ch[(i,j)]==0: del ch[(i,j)]
    return out
bad=0
for a in range(0,13):
    for b in range(0,a+1):
        br=branch(a,b)
        dim=sum(m*(p+1)*(q+1) for (p,q),m in br.items())
        wd=(a+2)*(b+1)*(a-b+1)*(a+b+3)//6  # Weyl dim? check
        triv=br.get((0,0),0)
        cs=[(c,br[(c,0)]) for c in range(1,a+b+1) if br.get((c,0),0)]
        exp_cs=[(a-b,1)] if a>b else []
        exp_triv=1 if a==b else 0
        if cs!=exp_cs or triv!=exp_triv: bad+=1; print("MISMATCH",a,b,triv,cs)
print("checked a<=12; mismatches:",bad)
print("V_{1,1} branching:",dict(branch(1,1)),"V_{2,2}:",dict(branch(2,2)),"V_{3,1}:",dict(branch(3,1)))
