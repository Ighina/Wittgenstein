# |sum c_k a_k - D| <= sum c_k |a_k - D| < eps when c_k>=0, sum c_k=1, |a_k-D|<eps for all k
from fractions import Fraction as F
import random
random.seed(1); bad=0
for t in range(20000):
    m=random.randint(1,6); D=F(random.randint(-50,50),7); eps=F(random.randint(1,40),13)
    a=[D+eps*F(random.randint(-999,999),1000) for _ in range(m)]
    c=[F(random.randint(0,5)) for _ in range(m)]
    if sum(c)==0: c[0]=F(1)
    s=sum(c); c=[x/s for x in c]
    lhs=abs(sum(ci*ai for ci,ai in zip(c,a))-D); mid=sum(ci*abs(ai-D) for ci,ai in zip(c,a))
    if not (lhs<=mid<eps): bad+=1
print("violations:",bad,"of 20000 (exact rationals, zero weights allowed)")
