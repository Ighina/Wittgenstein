import math
from fractions import Fraction
# claim: log(n*k*n^{1/k}/gamma) <= C log n log k log(1/gamma)
for base in (2, math.e):
  lg=lambda x: math.log(x)/math.log(base)
  # k=1: RHS = 0 for any C
  for n in (2,10,1000):
    for g in (0.5,0.1):
      lhs=lg(n*1*n/g); rhs=lg(n)*lg(1)*lg(1/g)
      print(f"base={base:.3g} k=1 n={n} gamma={g}: LHS={lhs:.4f} RHS/C={rhs}")
  # k>=2: sup ratio
  worst=0
  for n in [2,3,5,10,100,10**4,10**9]:
    for k in [2,3,4,10,100,10**6]:
      for g in [0.5,0.25,0.1,1e-3,1e-9]:
        r=lg(n*k*n**(1/k)/g)/(lg(n)*lg(k)*lg(1/g)); worst=max(worst,r)
  print(f"base={base:.3g} k>=2 worst ratio LHS/(logn logk log1/g) = {worst:.3f}")
