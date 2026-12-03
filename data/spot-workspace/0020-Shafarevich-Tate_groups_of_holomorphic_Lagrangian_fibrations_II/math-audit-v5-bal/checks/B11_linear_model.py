# Toy linear-algebra model of Prop 5.3.6 consequences (C83,C84,C87,C88).
# V=H^0(R^2), W=H^2(R^1); d2:V->W; lam:V->Q with lam(h0)=1, d2(h0)=0 (h0 lifts to X);
# d2phi = d2 + lam*phibar.  im r = ker d2, im r^phi = ker d2phi.
import sympy as sp, random
random.seed(1)
def kernel(M):
    return sp.Matrix.hstack(*M.nullspace()) if M.nullspace() else sp.zeros(M.shape[1],0)
def dim_inter_ker(A,B):
    return len(sp.Matrix.vstack(A,B).nullspace())
bad=0; trials=0
for t in range(300):
    n=random.randint(1,4); m=random.randint(1,3)
    D=sp.Matrix(n and m and [[random.randint(-2,2) for _ in range(n)] for _ in range(m)])
    lam=sp.Matrix([[random.randint(-2,2) for _ in range(n)]])
    # enforce existence of h0 with d2 h0=0, lam h0=1 (X hyperkahler)
    K=D.nullspace()
    h0=None
    for k in K:
        if (lam*k)[0]!=0: h0=k/(lam*k)[0]; break
    if h0 is None: continue
    phib=sp.Matrix([random.randint(-2,2) for _ in range(m)])
    Dphi=D+phib*lam
    trials+=1
    # C84: phibar!=0 => ker D ∩ ker Dphi = ker D ∩ ker lam
    if any(phib):
        if dim_inter_ker(D,Dphi)!=dim_inter_ker(D,lam): bad+=1; print("C84 fail")
    # C87: b2phi-b2 = rk r^phi - rk r = dim ker Dphi - dim ker D in {0,-1}
    diff=len(Dphi.nullspace())-len(D.nullspace())
    exists=any((lam*k)[0]!=0 for k in Dphi.nullspace())
    if diff not in (0,-1) or (diff==0)!=exists: bad+=1; print("C87 fail",diff,exists)
    # C88: exists fibre-nontrivial class on X^phi iff phibar in im D (rationally)
    inim = sp.Matrix.hstack(D,phib).rank()==D.rank()
    if inim!=exists: bad+=1; print("C88 fail")
    if inim and any(phib):
        xi=D.gauss_jordan_solve(phib)[0].subs({s:0 for s in D.gauss_jordan_solve(phib)[0].free_symbols})
        xp=(1+(lam*xi)[0])*h0-xi
        assert (lam*xp)[0]==1 and Dphi*xp==sp.zeros(m,1)
print("trials",trials,"failures",bad)
