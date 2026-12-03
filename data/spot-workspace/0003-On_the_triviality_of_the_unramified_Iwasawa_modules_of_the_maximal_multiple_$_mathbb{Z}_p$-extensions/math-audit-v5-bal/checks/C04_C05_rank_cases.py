# Degree-4 (C04) and degree-6 p=3 (C05): A(k) cyclic (rank of presentation mod p == n-1) forces a+b !=0 mod p
import itertools, sympy as sp
def rank_mod(M,p):
    return sp.Matrix(M).rank(iszerofunc=lambda e: e % p == 0) if False else int(sp.GF(p) and sp.Matrix(M).applyfunc(lambda e:e%p).rank()) # placeholder
def rk(M,p):
    # gaussian elimination over F_p
    M=[[e%p for e in r] for r in M]; r=0; n=len(M[0])
    for c in range(n):
        piv=next((i for i in range(r,len(M)) if M[i][c]),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],p-2,p)
        M[r]=[e*inv%p for e in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[r])]
        r+=1
    return r
for p in [3,5,7,11,13]:
    bad4=[(a,b) for a in range(p) for b in range(p) if rk([[a,b],[-b,a]],p)==1 and (a+b)%p==0]
    badV4=[(a,b) for a in range(p) for b in range(p) if rk([[a,-a],[b,b]],p)==1 and (a-b)%p==0]
    print(f"p={p}: deg4 C4/D8 cyclic & a+b=0: {bad4}; deg4 V4 cyclic & a-b=0: {badV4}")
# degree 6
for p in [3,5,7,11,13]:
    bad=[]; minors_ok=True
    for a,b,c in itertools.product(range(p),repeat=3):
        A=[[a,b,c],[-c,a,b],[-b,-c,a]]; r=rk(A,p)
        det=(a-b+c)*((a*a+b*c)+(b*b-a*c)+(c*c+a*b))
        mins=[(a*a+b*c)%p,(b*b-a*c)%p,(c*c+a*b)%p]
        cyc_paper = det%p==0 and any(mins)
        two_paper = not any(mins) and any(x%p for x in (a,b,c))
        if (r==2)!=cyc_paper or (r==1)!=two_paper or (r==3)!=(det%p!=0): minors_ok=False
        if r==2 and (a+b)%p==0: bad.append((a,b,c))
    print(f"p={p}: Cor4.1.6 equivalences match rank: {minors_ok}; #(cyclic & a+b=0) = {len(bad)}; e.g. {bad[:3]}")
a,b,c=sp.symbols('a b c')
print("det A - |A| =",sp.expand(sp.Matrix([[a,b,c],[-c,a,b],[-b,-c,a]]).det()-(a-b+c)*((a**2+b*c)+(b**2-a*c)+(c**2+a*b))))
print("|A| at b=-a minus (2a+c)(a-c)^2 =",sp.expand(((a-b+c)*((a**2+b*c)+(b**2-a*c)+(c**2+a*b))).subs(b,-a)-(2*a+c)*(a-c)**2))
