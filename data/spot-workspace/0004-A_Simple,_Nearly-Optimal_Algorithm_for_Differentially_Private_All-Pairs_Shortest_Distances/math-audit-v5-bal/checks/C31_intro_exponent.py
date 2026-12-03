import sympy as sp
n,k=sp.symbols('n k',positive=True)
intro=sp.sqrt(k*n**(1/(2*k)))
thm=sp.sqrt(k)*n**(1/(2*k))
r=sp.simplify(sp.powsimp(thm/intro,force=True))
print("Thm4.2 / intro =",r)
for N in [2**10,2**20,2**40]:
  for K in [1,2,3]:
    print(N,K,float(r.subs({n:N,k:K})))
