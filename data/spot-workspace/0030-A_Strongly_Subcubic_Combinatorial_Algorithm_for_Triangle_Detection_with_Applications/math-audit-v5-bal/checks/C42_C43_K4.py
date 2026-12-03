from sympy import symbols, Rational as R, solve, simplify, powsimp
import random, itertools, math
m,x=symbols('m x',positive=True)
sol=solve(m*x**2-(m/x)**R(10,3),x); print("balance x =",sol)
xs=m**R(7,16)
print("m x^2 =",powsimp(simplify(m*xs**2)),"; (m/x)^(10/3) =",powsimp(simplify((m/xs)**R(10,3))))
print("(omega+1)/2 =",(2.372+1)/2, " 15/8 =",15/8)
# floor version: ratio to m^(15/8) bounded for m>=1
worst=0
for M in list(range(1,5000))+[10**k for k in range(4,13)]:
    X=math.floor(M**(7/16)); t=M*X*X+(M/X)**(10/3); worst=max(worst,t/M**(15/8))
print("max (m x^2+(m/x)^(10/3))/m^(15/8) with floor, m in tested range:",worst)
# combinatorial: sum_{deg<=x} deg^3 <= 2 m x^2 ; #{deg>=x} <= 2m/x
random.seed(0); ok=True
for t in range(300):
    n=random.randint(2,40); p=random.random()
    E=[(a,b) for a,b in itertools.combinations(range(n),2) if random.random()<p]
    M=len(E)
    if M==0: continue
    deg=[0]*n
    for a,b in E: deg[a]+=1; deg[b]+=1
    X=max(1,math.floor(M**(7/16)))
    if sum(d**3 for d in deg if d<=X) > 2*M*X*X: ok=False
    if sum(1 for d in deg if d>=X) > 2*M/X: ok=False
print("degree bounds hold on random graphs:",ok)
