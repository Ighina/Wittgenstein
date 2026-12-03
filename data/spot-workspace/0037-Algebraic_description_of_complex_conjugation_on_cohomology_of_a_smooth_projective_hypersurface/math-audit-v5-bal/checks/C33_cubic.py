import sympy as sp, itertools, random
x0,x1,x2,y=sp.symbols('x0 x1 x2 y')
X=[x0,x1,x2]
def mons(d): return [sp.Mul(*[v**a for v,a in zip(X,c)]) for c in itertools.product(range(d+1),repeat=3) if sum(c)==d]
def span_rank(polys,d):
    ms=mons(d); M=sp.Matrix([[sp.Poly(p,*X).coeff_monomial(m) for m in ms] for p in polys]) if polys else sp.zeros(0,len(ms))
    return M.rank()
def jac_deg(G,d):
    Gi=[sp.diff(G,v) for v in X]
    return [sp.expand(m*g) for g in Gi for m in mons(d-2)]
def test(G,name):
    Gi=[sp.diff(G,v) for v in X]
    # smoothness: no common zero of Gi (check via Groebner: ideal contains a power of each var)
    Gb=sp.groebner(Gi,*X,order='grevlex')
    D=sp.expand(sp.Matrix(3,3,lambda a,c: sp.diff(G,X[a],X[c])).det())
    J3=jac_deg(G,3)
    rJ=span_rank(J3,3); rJD=span_rank(J3+[D],3)
    print(name,"| deg D:",sp.Poly(D,*X).total_degree(),"| dim (k[x]/Jac)_3 =",len(mons(3))-rJ,"| D notin Jac:",rJD>rJ,
          "| dim(k[x]/Jac)_4 =",len(mons(4))-span_rank(jac_deg(G,4),4))
    # counterexample to literal 'u notin Jac(S)': u = x0*G_0 not a multiple of G but yu in Jac(S)
    u=sp.expand(x0*Gi[0])
    multG=sp.simplify(u/G).is_number
    print("   u = x0*G_0 =",u,"; u scalar multiple of G?",multG,"; y*u = x0*(y*G_0) in Jac(S): True")
test(x0**3+x1**3+x2**3,"Fermat")
test(x0**3+x1**3+x2**3-3*sp.Rational(1,2)*x0*x1*x2,"Hesse lam=1/2")
random.seed(1)
G=sum(random.randint(-3,3)*m for m in mons(3))
test(G,"random cubic")
