import math, mpmath as mp
from fractions import Fraction
mp.mp.dps=50
# C12
print("C12 exp(-70)=", mp.e**-70, "<=1e-30:", mp.e**-70 <= mp.mpf(10)**-30)
# C13: 1-t<=e^{-t} on [0,1/2] (holds on all R)
bad=[t for t in [i/1000 for i in range(-3000,3001)] if 1-t > math.exp(-t)+1e-15]
print("C13 violations on [-3,3]:", bad[:5])
# C14: x=floor(m^{1/3}), m<=n(n-1)/2 => x/n<=1/2 ; exhaustive n<=2000, m max
def icbrt(m):
    x=round(m**(1/3))
    while x**3>m: x-=1
    while (x+1)**3<=m: x+=1
    return x
viol=[(n,icbrt(n*(n-1)//2)) for n in range(1,5001) if 2*icbrt(n*(n-1)//2)>n]
print("C14 violations n in [1,5000] (any n, not only n>=4):", viol)
# C11: (1-x/n)^ceil(70n/x) <= (1-x/n)^(70n/x) <= e^-70 for 1<=x<=n integers
worst=mp.mpf(0); cnt=0
for n in range(1,400):
    for x in range(1,n+1):
        b=mp.mpf(1)-mp.mpf(x)/n
        a1=b**math.ceil(Fraction(70*n,x)); a2=b**(mp.mpf(70*n)/x)
        if not (a1<=a2<=mp.e**-70): cnt+=1
        worst=max(worst,a2/mp.e**-70)
print("C11 violations:",cnt," max ratio (1-x/n)^(70n/x)/e^-70 =",worst)
