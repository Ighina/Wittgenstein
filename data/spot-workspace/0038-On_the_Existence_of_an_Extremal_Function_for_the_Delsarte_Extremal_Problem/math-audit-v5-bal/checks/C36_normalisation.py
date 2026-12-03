# C36: 0<a<1, D>0, I>=D  =>  I/a >= D/a > D ; random + exact boundary checks
from fractions import Fraction as F
import random
random.seed(0); bad=0
for _ in range(100000):
    a=F(random.randint(1,999),1000); D=F(random.randint(1,1000),7); I=D+F(random.randint(0,1000),13)
    if not (I/a>=D/a>D): bad+=1
print("C36 violations:",bad)
# boundary a=1: strict fails (expected; paper excludes a=1)
print("a=1, I=D: D/a > D ?", F(5)/1>F(5))
