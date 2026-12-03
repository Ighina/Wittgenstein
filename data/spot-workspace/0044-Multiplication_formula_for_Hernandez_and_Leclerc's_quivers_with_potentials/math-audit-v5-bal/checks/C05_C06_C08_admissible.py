# Admissible sequences for A2 and A3, check (a) image of s->(i_s,p_s) vs \hat I parity,
# (b) Q_GLS(c) vs Gamma orientation under s->(i_s,p_s), (c) sign of (p_a-p_b)/2 on i-boxes.
import itertools
def build(n, word, star, N=40, shift=0):
    l=len(word); i={}
    for k in range(1,l+1): i[k]=word[k-1]
    for k in range(l+1, N+1): i[k]=star[i[k-l]]
    for k in range(0, -N, -1): i[k]=[a for a in star if star[a]==i[k+l]][0]
    ks=sorted(i)
    def nxt(s):
        for t in ks:
            if t>s and i[t]==i[s]: return t
    def prv(s):
        for t in reversed(ks):
            if t<s and i[t]==i[s]: return t
    # solve p from (1),(2) by propagation
    p={ks[len(ks)//2]: shift}; changed=True
    cons=[]
    for s in ks:
        sp=nxt(s)
        if sp is not None: cons.append((s,sp,2))
        for t in ks:
            if abs(i[t]-i[s])==1:
                tm=prv(t); sp2=nxt(s)
                if tm is not None and sp2 is not None and tm<s<t<sp2: cons.append((s,t,1))
    while changed:
        changed=False
        for (s,t,d) in cons:
            if s in p and t not in p: p[t]=p[s]+d; changed=True
            elif t in p and s not in p: p[s]=p[t]-d; changed=True
    ok=all(p[t]==p[s]+d for (s,t,d) in cons if s in p and t in p)
    return i,p,ks,nxt,prv,ok
def b(a,c): return 2 if a==c else (-1 if abs(a-c)==1 else 0)
for name,n,word,star in [("A2",2,[1,2,1],{1:2,2:1}),("A3",3,[1,2,1,3,2,1],{1:3,2:2,3:1})]:
    i,p,ks,nxt,prv,ok=build(n,word,star)
    inner=[s for s in ks if -15<=s<=15]
    print(name,"constraints consistent:",ok)
    # Q_GLS arrows
    Q=set()
    for s in inner:
        sm=prv(s)
        if sm is not None and sm in inner: Q.add((s,sm))
        for t in inner:
            if abs(i[s]-i[t])==1:
                tm=prv(t)
                if sm is not None and tm is not None and sm<tm<s<t: Q.add((s,t))
    img=[((i[s],p[s]),(i[t],p[t])) for (s,t) in Q]
    inG=sum(1 for (x,y) in img if y[1]==x[1]+b(x[0],y[0]))
    inGop=sum(1 for (x,y) in img if x[1]==y[1]+b(y[0],x[0]))
    print(" Q_GLS arrows:",len(Q)," mapped into Gamma:",inG," mapped into Gamma^op:",inGop)
    print(" sample:",sorted(img)[:3])
    # parity of p_s - i_s : image lies in one parity class; shifting p by 1 still admissible
    par={(p[s]-i[s])%2 for s in inner}
    print(" parity classes of p_s - i_s in image:",par)
    _,p1,_,_,_,ok1=build(n,word,star,shift=1)
    print(" shifted-by-1 p also admissible:",ok1," parity:",{(p1[s]-i[s])%2 for s in inner})
    # i-boxes a<b
    ks2=[(a,bb) for a in inner for bb in inner if a<bb and i[a]==i[bb]]
    print(" i-boxes a<b:",len(ks2)," max (p_a-p_b)/2:",max((p[a]-p[bb])/2 for a,bb in ks2))
