# Check h^0(End Omega^1_{P^n}) = 1 and h^0(Omega^2_{P^n}) = 0 via Bott's formula,
# using Euler sequence 0->Omega->Omega(1)^{n+1}->Omega(x)T->0.
from math import comb
def bott(n,p,q,k):
    # h^q(P^n, Omega^p(k))
    if q==0:
        if k>p: return comb(k+n-p,k)*comb(k-1,p)
        if k==0 and p==0: return 1
        return 0
    if q==n:
        return bott(n,n-p,0,-k)
    if 0<q<n:
        return 1 if (k==0 and p==q) else 0
for n in range(1,8):
    h0O1=bott(n,1,0,1); h1O1=bott(n,1,1,1); h1O=bott(n,1,1,0); h0O=bott(n,1,0,0)
    # long exact: 0->H0(Om)->H0(Om(1))^{n+1}->H0(End)->H1(Om)->H1(Om(1))^{n+1}
    assert h0O==0 and h0O1==0
    h0End = (n+1)*h0O1 - h0O + (h1O if h1O1==0 else None)
    print(n, "h0(End Omega^1)=",h0End, " h0(Omega^2)=",bott(n,2,0,0) if n>=2 else 0,
          " h^0,h^1 of Omega^2:", [bott(n,2,q,0) if n>=2 else 0 for q in (0,1)])
