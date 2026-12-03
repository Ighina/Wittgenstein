import sympy as sp, itertools, random
def run(n,e,G=None,name=""):
    X=sp.symbols('x0:%d'%(n+1))
    def mons(d): return [] if d<0 else [sp.Mul(*[v**a for v,a in zip(X,c)]) for c in itertools.product(range(d+1),repeat=n+1) if sum(c)==d]
    if G is None: G=sum(v**e for v in X)
    Gi=[sp.diff(G,v) for v in X]
    s=(n+1)*(e-2)
    J=[sp.expand(m*g) for g in Gi for m in mons(s-(e-1))]
    ms=mons(s)
    def rk(L): return sp.Matrix([[sp.Poly(p,*X).coeff_monomial(m) for m in ms] for p in L]).rank() if L else 0
    D=sp.expand(sp.Matrix(n+1,n+1,lambda a,c: sp.diff(G,X[a],X[c])).det())
    r=rk(J)
    print(name,"n=%d e=%d"%(n,e),"deg D =",sp.Poly(D,*X).total_degree() if D!=0 else None,"target",s,
          "| socle dim =",len(ms)-r,"| D notin Jac:",rk(J+[D])>r)
for n,e in [(1,2),(1,3),(2,2),(2,3),(2,4),(3,3),(1,5)]: run(n,e,name="Fermat")
x=sp.symbols('x0:3'); run(2,4,G=x[0]**4+x[1]**4+x[2]**4+x[0]**2*x[1]*x[2]-x[1]**3*x[2],name="perturbed quartic")
