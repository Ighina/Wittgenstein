import sympy as sp
n,k,i=sp.symbols('n k i',positive=True)
a=n**(-(i+2)/k); b=n**(-(i+1)/k)
lhs=a+(1-a)*(n**(1-(i+1)/k)-n**(1-(i+2)/k))/(n-n**(1-(i+2)/k))
print("simplify(lhs-rhs) =",sp.simplify(sp.powsimp(sp.expand_power_exp(lhs-b),force=True)))
for nv,kv,iv in [(16,4,1),(64,3,1),(4096,6,3),(10**6,5,2),(2,2,0)]:
    print(nv,kv,iv, sp.nsimplify(lhs.subs({n:nv,k:kv,i:iv})-b.subs({n:nv,k:kv,i:iv})).evalf(30))
