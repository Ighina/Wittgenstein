# torsion of C/Lambda, Lambda = Z-span of generators, equals (Q Lambda)/Lambda: check on Lambda=Z[1,sqrt2,i]
# x = sum q_k g_k with rational q_k: n x in Lambda for n = lcm(denominators); conversely n x = l in Lambda -> x = l/n in Q Lambda.
from fractions import Fraction as F
from math import lcm
import random
random.seed(0)
ok=True
for _ in range(1000):
    q=[F(random.randint(-20,20),random.randint(1,12)) for _ in range(3)]
    N=lcm(*[x.denominator for x in q])
    ok&= all((N*x).denominator==1 for x in q)
print("Q-span elements are torsion:",ok)
