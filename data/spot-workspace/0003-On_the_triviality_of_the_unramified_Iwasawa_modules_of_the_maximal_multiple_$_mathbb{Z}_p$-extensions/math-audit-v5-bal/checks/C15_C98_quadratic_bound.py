# C15: d(d-1)/2 <= r  =>  d <= (1+sqrt(1+8r))/2 ; C98: r1=0,r2=n/2,nu=0 => 1+8r = 4n-7, bound < 3
import sympy as sp
bad=[]
for r in range(0,400):
    B=(1+sp.sqrt(1+8*r))/2
    for d in range(0,60):
        if d*(d-1)//2 <= r and not (d <= B): bad.append((d,r))
        # tightness: largest d satisfying d(d-1)/2<=r equals floor(B)
    dmax=max(d for d in range(0,60) if d*(d-1)//2<=r)
    if dmax != sp.floor(B): bad.append(('tight',r,dmax,sp.floor(B)))
print("C15 violations:", bad[:5], "count", len(bad))
n=sp.symbols('n')
print("1+8(0+n/2+0-1) =", sp.expand(1+8*(0+n/2+0-1)))
for nn in [2,4,6]:
    B=(1+sp.sqrt(4*nn-7))/2
    print(nn, B, sp.N(B), "B<3:", bool(B<3), "max integer d:", sp.floor(B))
