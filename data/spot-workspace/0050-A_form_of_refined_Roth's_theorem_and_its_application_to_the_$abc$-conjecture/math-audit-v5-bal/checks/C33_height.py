# h(y)=log max(|a|,|b|,|c|) for coprime integers y=[a:b:c]; h(x)=log sqrt(num^2+den^2) per paper def over Q
from fractions import Fraction
from math import log, sqrt, gcd
import random
def h(x):
    x=Fraction(x); return log(sqrt(x.numerator**2+x.denominator**2))
worst=0
random.seed(1)
for _ in range(20000):
    a=random.randint(-10**8,10**8); c=random.randint(1,10**8)
    if a==0 or gcd(a,c)!=1: continue
    b=-a-c  # a+b+c=0
    if b==0: continue
    hy=log(max(abs(a),abs(b),abs(c)))
    d=hy-max(h(Fraction(a,c)),h(Fraction(b,c)))
    worst=max(worst,abs(d))
print("with a+b+c=0: max |h(y)-max(h(a/c),h(b/c))| =",worst)
# without the relation: y=[q:p:pq]
for p,q in [(10007,10009),(1000003,1000033)]:
    hy=log(p*q); print("no relation p,q=",p,q," h(y)-max =",hy-max(h(Fraction(q,p*q)),h(Fraction(p,p*q))))
