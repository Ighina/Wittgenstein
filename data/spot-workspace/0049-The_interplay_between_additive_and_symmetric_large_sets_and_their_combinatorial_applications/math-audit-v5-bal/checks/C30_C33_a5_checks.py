# Checks for batch a5: C30-C33, C52 (exact integer arithmetic)
import itertools, random
from functools import reduce
def odot(t,a,b): return a*b - t*(a+b) + t*t + t
def oplus(t,a,b): return a+b-t
R=range(-6,7)
# 1. absorbing elements: 0 for (Z,.), t for odot_t
assert all(odot(t,t,b)==t and odot(t,b,t)==t for t in R for b in R)
print("t is absorbing for odot_t on all tested (t,b): OK  -> K(betaZ,odot_t)={t^}, K(betaZ,.)={0^}")
# 2. h(x)=x-t iso (Z,+,.) -> (Z,oplus_{-t},odot_{-t})
assert all(oplus(-t,a-t,b-t)==a+b-t and odot(-t,a-t,b-t)==a*b-t for t in R for a in R for b in R)
print("h(x)=x-t is a ring iso onto (oplus_{-t},odot_{-t}): OK")
# 3. t + FS_{-t}(u-t) = FS(u); t + sigma_{-t}(v-t) = FP(v)
def fs(op,xs):
    out=set()
    for r in range(1,len(xs)+1):
        for c in itertools.combinations(xs,r): out.add(reduce(op,c))
    return out
for _ in range(200):
    t=random.randint(-5,5); u=random.sample(range(-20,20),4)
    assert {t+s for s in fs(lambda a,b:oplus(-t,a,b),[x-t for x in u])}==fs(lambda a,b:a+b,u)
    assert {t+s for s in fs(lambda a,b:odot(-t,a,b),[x-t for x in u])}==fs(lambda a,b:a*b,u)
print("t+FS_{-t}(u-t)=FS(u), t+sigma_{-t}(v-t)=FP(v): OK (200 random)")
# 4. C33: from FS_{-t}(y) subset h(A)=A-t one gets t+FS_{-t}(y) subset A, NOT subset A-t
t=3; u=[1,2,4]; A=fs(lambda a,b:a+b,u)        # A = FS(u)
y=[x-t for x in u]; S=fs(lambda a,b:oplus(-t,a,b),y)
Amt={a-t for a in A}
print("FS_{-t}(y) subset A-t:", S<=Amt, "| t+FS_{-t}(y) subset A:", {t+s for s in S}<=A,
      "| t+FS_{-t}(y) subset A-t (paper):", {t+s for s in S}<=Amt)
# 5. C31: f odot (x1 odot x2) is not of the form (f1 odot x1) odot (f2 odot x2) in general
t=0; F=[2]; x=[3,5]
target={odot(t,f,odot(t,x[0],x[1])) for f in F}
prods={odot(t,odot(t,f1,x[0]),odot(t,f2,x[1])) for f1 in F for f2 in F}|{odot(t,f,xi) for f in F for xi in x}
print("C31: F odot sigma(x) =",target,"; sigma(<F_n odot x_n>) =",prods,"; contained:",target<=prods)
