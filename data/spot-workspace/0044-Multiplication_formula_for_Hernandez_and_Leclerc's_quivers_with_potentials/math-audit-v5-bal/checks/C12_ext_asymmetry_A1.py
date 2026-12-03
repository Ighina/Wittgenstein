# Type A1 (n=1, simply-laced, b_11=2). Q~ has one vertex and the loop eps; relations (1),(2) are empty,
# so Pi~ = k[eps], deg eps = (2,0). Gamma: (1,r)->(1,r+2); no oriented cycles with i!=j, so S=0, J=0 and
# A = path algebra of the linear quiver ... -> (1,-6) -> (1,-4) -> (1,-2) -> (1,0)   (hereditary).
# Phi(M)(eps(p)) maps M_p -> M_{p+2}.  Graded k[eps]-modules free over Pi(l)=k[eps]/eps^l are sums of
# shifted k[eps]/eps^l, i.e. interval reps of length l.  We compute dim Ext^1_A both ways.
import sympy as sp, itertools
V=[-6,-4,-2,0]; arrows=[(V[i],V[i+1]) for i in range(len(V)-1)]
def interval(lo,length):   # Phi of q^? k[eps]/eps^length starting at degree lo
    dims={v:(1 if lo<=v<lo+2*length else 0) for v in V}
    maps={(x,y):sp.Matrix([[1]]) if dims[x] and dims[y] else sp.zeros(dims[y],dims[x]) for x,y in arrows}
    return dims,maps
def hom_dim(M,N):
    (dm,mm),(dn,mn)=M,N
    syms={v:sp.Matrix(dn[v],dm[v],lambda i,j:sp.Symbol(f"f{v}_{i}_{j}")) for v in V}
    allsyms=[s for v in V for s in syms[v]]
    eqs=[]
    for x,y in arrows:
        eqs+=list(mn[(x,y)]*syms[x]-syms[y]*mm[(x,y)])
    if not allsyms: return 0
    Amat=sp.Matrix([[sp.diff(e,s) for s in allsyms] for e in eqs]) if eqs else sp.zeros(0,len(allsyms))
    return len(allsyms)-(Amat.rank() if eqs else 0)
def euler(M,N):
    dm,dn=M[0],N[0]
    return sum(dm[v]*dn[v] for v in V)-sum(dm[x]*dn[y] for x,y in arrows)
def ext1(M,N): return hom_dim(M,N)-euler(M,N)
print("l=1 (every module free over Pi(1)=k): simples S_v = interval(v,1)")
for a,b in [(-2,0),(-4,-2)]:
    S1,S2=interval(a,1),interval(b,1)
    print(f"  dim Ext1(S_{a},S_{b}) = {ext1(S1,S2)},  dim Ext1(S_{b},S_{a}) = {ext1(S2,S1)}")
print("l=2: locally free modules = intervals of length 2")
for a,b in itertools.permutations([-6,-4,-2],2):
    M,N=interval(a,2),interval(b,2)
    e1,e2=ext1(M,N),ext1(N,M)
    if e1!=e2: print(f"  [{a},{a+2}] vs [{b},{b+2}]: dim Ext1(M,N)={e1}, dim Ext1(N,M)={e2}")
