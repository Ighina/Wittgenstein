from fractions import Fraction as F
import itertools
bad=0
for t in range(0,60):
    for num in range(0,41):
        x=F(num,40)
        if (1-x)**t > 1/(1+x*t): bad+=1;print("FAIL",t,x)
print("violations of (1-x)^t <= 1/(1+xt), x in [0,1] step 1/40, t<60:",bad)
# n(1-1/(1+at/n)) == a t/(1+at/n)
for n,a,t in [(16,4,7),(100,3,9),(4096,16,13309)]:
    print(n,a,t, F(n)*(1-1/(1+F(a*t,n))) == F(a*t)/(1+F(a*t,n)))
