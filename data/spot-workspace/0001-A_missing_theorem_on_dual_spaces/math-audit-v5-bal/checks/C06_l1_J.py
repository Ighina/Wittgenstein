import sympy as sp, random
from fractions import Fraction as F
def J(a):
    b=[0]*len(a)
    for k in range(0,len(a),2):
        b[k]=-a[k+1]; b[k+1]=a[k]
    return b
ok=True
for n in [2,4,6,10]:
    for _ in range(200):
        a=[F(random.randint(-9,9),random.randint(1,9)) for _ in range(n)]
        if J(J(a))!=[-x for x in a]: ok=False
        if sum(abs(x) for x in J(a))!=sum(abs(x) for x in a): ok=False
print("J^2=-I and ||Ja||_1=||a||_1 on random rational vectors:",ok)
# sI+tJ on e1 with s=t=1/sqrt2
s=t=sp.sqrt(2)/2
print("||(sI+tJ)e1||_1 =", sp.nsimplify(abs(s)+abs(t)), "(not 1, so this J is not an isometric complex structure)")
