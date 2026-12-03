import itertools, sympy as sp
def rank_mod(M,p):
    M=[r[:] for r in M]; r=0
    for c in range(3):
        piv=next((i for i in range(r,3) if M[i][c]%p),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],-1,p)
        M[r]=[v*inv%p for v in M[r]]
        for i in range(3):
            if i!=r and M[i][c]%p: f=M[i][c]; M[i]=[(M[i][j]-f*M[r][j])%p for j in range(3)]
        r+=1
    return r
bad=0
for p in [3,5,7,11,13,17]:
    for a,b in itertools.product(range(p),repeat=2):
        r=rank_mod([[1,0,0],[0,a,b],[0,-b,a]],p); d=3-r
        i=(d==0)==((a*a+b*b)%p!=0); ii=(d==1)==(a%p!=0 and b%p!=0 and (a*a+b*b)%p==0); iii=(d==2)==(a%p==0 and b%p==0)
        # redundancy of I_pbar row (0,a-b,a+b) = row2+row3
        if not(i and ii and iii): bad+=1; print("fail",p,a,b)
print("Cor 3.1.5 trichotomy failures:",bad)
