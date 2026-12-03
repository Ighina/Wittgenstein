import sympy as sp
n,L,g,eps=sp.symbols('n L gamma epsilon',positive=True)
ln=sp.log(n)
s=sp.sqrt(n)/(ln*sp.sqrt(L))
# bound (5) with log(2sn/gamma) -> log n * log(1/gamma) (Prop E.2), bound (2)
b5=sp.sqrt(s)*ln**sp.Rational(3,2)*sp.sqrt(L)*ln*sp.log(1/g)/eps
b2=sp.sqrt(n/s)*ln**sp.Rational(3,2)*sp.log(1/g)/eps
target=n**sp.Rational(1,4)*ln**2*sp.sqrt(L)*sp.log(1/g)/eps
print("b5/target =",sp.simplify(sp.powsimp(b5/target,force=True)))
print("b2/target =",sp.simplify(sp.powsimp(b2/target,force=True)))
# L=log(2/delta)>=log 2 so L^{-1/4} <= (log 2)^{-1/4}
print("max L^-1/4 over L>=log2:",float(sp.log(2)**sp.Rational(-1,4)))
# s<1 regime (tiny delta): clamp s=1; check b2(s=1)<=C*target when sqrt(n)<log n*sqrt(L)
import math
worst=0
for N in [2,4,16,100,10**4,10**8]:
  for Lv in [0.7,1,10,1e3,1e6,1e12]:
    sv=math.sqrt(N)/(math.log(N)*math.sqrt(Lv))
    if sv<1:
      r=(math.sqrt(N)*math.log(N)**1.5)/(N**0.25*math.log(N)**2*math.sqrt(Lv)); worst=max(worst,r)
print("worst b2(s=1)/target ratio in s<1 regime:",worst)
