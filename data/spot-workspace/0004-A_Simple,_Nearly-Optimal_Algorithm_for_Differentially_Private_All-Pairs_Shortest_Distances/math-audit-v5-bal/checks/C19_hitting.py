import math
from fractions import Fraction
# (1-s/n)^t <= n^-4 with t = ceil(10 (n/s) ln n), also log2 variant; plus without-replacement prob
worst=0
for n in range(2,400):
    for s in range(1,n):
        for logf in (math.log, math.log2):
            t=math.ceil(10*(n/s)*logf(n))
            v=(1-s/n)**t * n**4
            worst=max(worst,v)
print("max (1-s/n)^t * n^4 over n<400, 1<=s<n, ln/log2:", worst)
# without replacement: P(no hit of l path vertices) = C(n-l,s)/C(n,s) vs n^-4 for l=t+1
bad=0
for n in range(2,200):
    for s in range(1,n):
        t=math.ceil(10*(n/s)*math.log(n)); l=t+2
        if l>n: continue
        p=Fraction(math.comb(n-l,s),math.comb(n,s))
        if p>Fraction(1,n**4): bad+=1
print("without-replacement violations:",bad)
