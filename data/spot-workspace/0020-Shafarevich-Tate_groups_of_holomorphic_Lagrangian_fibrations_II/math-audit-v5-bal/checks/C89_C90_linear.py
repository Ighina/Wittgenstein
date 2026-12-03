# Abstract linear model: V = H^0(R^2), W = H^2(R^1); d2: V->W linear, lam: V->Q linear,
# d2phi(x) = d2(x) + lam(x)*phibar.  Check C89 (forward) and C90 (converse) on random instances.
import sympy as sp, random
random.seed(1)
bad=0
for trial in range(300):
    n=random.randint(1,4); m=random.randint(1,4)
    D=sp.Matrix(m,n,lambda i,j: random.randint(-3,3))
    L=sp.Matrix(1,n,lambda i,j: random.randint(-3,3))
    if L.is_zero_matrix: continue
    # C90: phibar in im d2, h0 with lam=1 and d2 h0=0 (h0 must exist: hypothesis)
    xi=sp.Matrix(n,1,lambda i,j: random.randint(-3,3)); phib=D*xi
    # find h0 in ker D with L h0 = 1, if any
    K=D.nullspace(); cands=[k for k in K if (L*k)[0]!=0]
    if cands:
        h0=cands[0]/(L*cands[0])[0]
        lx=(L*xi)[0]; xp=(1+lx)*h0-xi
        assert (L*xp)[0]==1
        assert (D*xp+(L*xp)[0]*phib).is_zero_matrix
    # C89: any h with d2phi(h)=0, lam(h)!=0 => phib = -D h/lam(h) in im D
    phib2=sp.Matrix(m,1,lambda i,j: random.randint(-3,3))
    M=D+phib2*L  # d2phi matrix
    for k in M.nullspace():
        lk=(L*k)[0]
        if lk!=0:
            assert phib2 == -D*k/lk
print("all checks passed")
