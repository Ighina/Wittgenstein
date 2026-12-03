import sympy as sp, numpy as np
# symbolic: q bilinear symmetric, q(eta)=0
qb,qbe,qe,k=sp.symbols('qb qbe qe k',real=True)
expr=qb+2*k*qbe+k**2*qe
print("q(b'+k eta) =",sp.expand(expr),"; with q(eta)=0 ->",expr.subs(qe,0))
print("q(b')=-5,q(b',eta)=0 -> never positive:", (expr.subs({qe:0,qbe:0,qb:-5})))
print("q(b')=-5,q(b',eta)=-1 -> k=10:", expr.subs({qe:0,qbe:-1,qb:-5,k:10}))
# signature (1,n) model of H^{1,1}_R: x in positive cone, y isotropic nonzero in closure of same component => q(x,y)>0
rng=np.random.default_rng(0); n=19; G=np.diag([1.0]+[-1.0]*n); bad=0
for _ in range(100000):
    v=rng.normal(size=n); x=np.r_[np.linalg.norm(v)*(1+rng.random()),v]   # q(x)>0, x0>0
    w=rng.normal(size=n); y=np.r_[np.linalg.norm(w),w]                   # q(y)=0, y0>0
    if x@G@y<=0: bad+=1
print("random trials with q(x,y)<=0 (same component):",bad)
# C59 sign issue: x in positive cone => -x has q(-x)=q(x)>0 too
x=np.r_[2.0,np.ones(n)*0.1]; print("q(x)=",x@G@x,"q(-x)=",(-x)@G@(-x))
