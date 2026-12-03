# C05: kappa=Q, S={inf}, q=2, a1=0,a2=1, x=a/c with a+b=c coprime.
# check Nbar(x,inf)+Nbar(x,0)+Nbar(x,1) = log r(abc), and h(x)=log sqrt(a^2+c^2)
import math, random
from sympy import primefactors, gcd
random.seed(0); bad=0
for _ in range(3000):
    a=random.randint(-10**5,10**5); b=random.randint(-10**5,10**5)
    if a==0 or b==0 or a+b==0 or gcd(a,b)!=1: continue
    c=a+b
    Ninf=sum(math.log(p) for p in primefactors(abs(c)))   # poles of x=a/c
    N0=sum(math.log(p) for p in primefactors(abs(a)))     # zeros of x
    N1=sum(math.log(p) for p in primefactors(abs(b)))     # zeros of x-1=-b/c
    r=math.prod(primefactors(abs(a*b*c)))
    if abs(Ninf+N0+N1-math.log(r))>1e-9: bad+=1
    h=math.log(math.sqrt(a*a+c*c))   # H_Q(a/c)=sqrt(1+x^2)*|c|
    assert abs(h-math.log(max(abs(a),abs(b),abs(c))))<=math.log(math.sqrt(5))+1e-9
print("radical identity failures:",bad)
