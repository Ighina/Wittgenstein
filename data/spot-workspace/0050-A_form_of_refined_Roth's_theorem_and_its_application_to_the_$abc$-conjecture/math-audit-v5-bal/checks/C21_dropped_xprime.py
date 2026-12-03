from fractions import Fraction as F
import random, math
def p(r): return max(F(1),r)
# C21 first inequality of l.378: all |x-a_i|>delta/2 => prod_j |x'/(x-a_j)|_+ <= (2/delta)_+^q
a=[F(0),F(1)]; q=2
delta=min(abs(a[i]-a[j]) for i in range(q) for j in range(i+1,q))
x=F(10); xp=F(1000)
assert all(abs(x-ai)>delta/2 for ai in a)
lhs=1
for ai in a: lhs*=p(abs(xp/(x-ai)))
rhs=p(2/delta)**q
print("C21: x=10, x'=1000, a=(0,1): LHS =",lhs,"=",float(lhs),"  RHS (2/delta)_+^q =",rhs, " holds?", lhs<=rhs)
# correct bound uses (2|x'|/delta)_+^q
print("   corrected bound (2|x'|/delta)_+^q =", p(2*abs(xp)/delta)**q, lhs<=p(2*abs(xp)/delta)**q)
# (17) with c_v independent of x': ratio RHS/LHS for x'=x^2, x->inf
print("C20/(17) uniformity in x': ratio |x'Q|_+^q / prod |x'/(x-a_j)|_+  with x'=x^2")
for R in [10,100,1000,10**6]:
    x=F(R); xp=x*x
    L=1
    for ai in a: L*=p(abs(xp/(x-ai)))
    Rr=p(abs(xp/((x-a[0])*(x-a[1]))))**q
    print("  x=",R," ratio=",float(Rr/L))
# (17) with fixed x' and c_v=min(1,(dl/2+lam)^-(q-1)q, (2|x'|/delta)_+^-q): random test
random.seed(1); bad=0
for t in range(20000):
    q=random.randint(2,4); a=random.sample(range(-6,7),q); a=[F(v) for v in a]
    delta=min(abs(a[i]-a[j]) for i in range(q) for j in range(i+1,q))
    lam=max(abs(a[i]-a[j]) for i in range(q) for j in range(q))
    xp=F(random.randint(-50,50),random.randint(1,10)) or F(1)
    c=min(F(1),(delta/2+lam)**(-(q-1)*q),(1/p(2*abs(xp)/delta))**q)
    x=F(random.randint(-2000,2000),random.randint(1,300))
    if x in a: continue
    L=1;P=1
    for ai in a: L*=p(abs(xp/(x-ai))); P*=(x-ai)
    if c*L>p(abs(xp/P))**q: bad+=1
print("(17) with x'-dependent c_v, random fixed-x' tests, failures:",bad)
# C22 / (18) uniformity: kappa=Q, S={inf}, a=0,1; S_x'(x)-2m(x'Q) with x'=x^2
print("(18) uniformity: S_{x'}(x)-2m(x'Q,inf) for x'=x^2 (archimedean only, log^+)")
lp=lambda r: max(0.0, math.log(r))
for R in [10,10**3,10**6,10**9]:
    x=R; xp=R*R
    S=(lp(xp/abs(x))+lp(xp/abs(x-1)))/2 + lp(xp/abs(x*(x-1)))
    print("  x=",R," S-2m =",S-2*lp(xp/abs(x*(x-1))))
