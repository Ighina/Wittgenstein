# C01: check max{1,1/|x-a|} <= 1/chi(x,a) <= C(|a|) max{1,1/|x-a|}
from fractions import Fraction as F
import random, math
def vp(n,p):
    if n==0: return 10**9
    k=0
    while n%p==0: n//=p;k+=1
    return k
def absp(x,p):  # x Fraction
    return F(p)**(-(vp(x.numerator,p)-vp(x.denominator,p)))
random.seed(1)
bad_prod=0; bad_max=0; worst=0; ex=None
for _ in range(20000):
    p=random.choice([2,3,5,7])
    a=F(random.randint(-60,60),random.randint(1,60)); x=F(random.randint(-60,60),random.randint(1,60))
    if x==a: continue
    d=absp(x-a,p); ax=absp(x,p) if x else F(0); aa=absp(a,p) if a else F(0)
    lo=max(F(1),1/d)
    inv_prod=max(1,ax)*max(1,aa)/d          # reading |x|^v |a|^v
    inv_max=max(ax,aa)/d                     # literal binary-join reading
    C=max(1,aa)**2
    if not(lo<=inv_prod<=C*lo): bad_prod+=1
    if inv_max<lo:
        bad_max+=1
        if ex is None: ex=(p,a,x,inv_max,lo)
print("non-arch product reading violations:",bad_prod)
print("non-arch literal max reading lower-bound violations:",bad_max,"first:",ex)
# archimedean
bad=0
for _ in range(200000):
    a=complex(random.uniform(-5,5),random.uniform(-5,5)); x=complex(random.gauss(0,10),random.gauss(0,10))
    d=abs(x-a); inv=math.sqrt(1+abs(x)**2)*math.sqrt(1+abs(a)**2)/d
    lo=max(1,1/d); C=2*(1+abs(a)**2)
    if not(lo<=inv*(1+1e-12) and inv<=C*lo*(1+1e-12)): bad+=1
print("archimedean violations (C=2(1+|a|^2)):",bad)
