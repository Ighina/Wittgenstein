import random, math
from mpmath import quad, log, mpf
bad=0
for _ in range(2000):
    r0=random.uniform(0.01,5); r=r0+random.uniform(0.01,5); s=random.uniform(1e-3,r*1.2)
    lhs = math.log(r/max(s,r0)) if s<r else 0.0   # int_{r0}^r (1/t) 1[s<t] dt
    rhs = (math.log(r/s) if s<r else 0)-(math.log(r0/s) if s<r0 else 0)
    bad += abs(lhs-rhs)>1e-12
print("kernel mismatches:",bad)
