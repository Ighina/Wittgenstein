# Numerical Lovasz theta via theta(G) = min lambda_max(A), A sym, a_ij=1 if i=j or ij non-adjacent,
# free on edges (Lovasz 1979 Thm 3, paper's Thm 5). Smooth log-sum-exp + L-BFGS => upper estimate.
import itertools, numpy as np
from scipy.optimize import minimize
def theta(n,E):
    E=[tuple(e) for e in E]
    if not E: return float(n)
    def build(x):
        A=np.ones((n,n))
        for k,(i,j) in enumerate(E): A[i,j]=A[j,i]=x[k]
        return A
    best=np.inf; x=np.zeros(len(E))
    for beta in [5,20,80,300,1500]:
        def f(x):
            w,V=np.linalg.eigh(build(x)); mx=w.max(); s=np.exp(beta*(w-mx)); p=s/s.sum()
            val=mx+np.log(s.sum())/beta; Gm=(V*p)@V.T
            g=np.array([2*Gm[i,j] for i,j in E]); return val,g
        x=minimize(f,x,jac=True,method='L-BFGS-B',options={'maxiter':5000}).x
        best=min(best,np.linalg.eigvalsh(build(x)).max())
    return best
def cyc(n): return [frozenset((i,(i+1)%n)) for i in range(n)]
def alpha(n,E):
    S=set(map(frozenset,E))
    for k in range(n,0,-1):
        for c in itertools.combinations(range(n),k):
            if all(frozenset(p) not in S for p in itertools.combinations(c,2)): return k
    return 0
def prod(G,n,H,m,kind):
    V=list(itertools.product(range(n),range(m))); idx={v:i for i,v in enumerate(V)}; E=[]
    G=set(G); H=set(H)
    for a,b in itertools.combinations(V,2):
        ga=frozenset((a[0],b[0])) in G; ha=frozenset((a[1],b[1])) in H
        if kind=='strong': ok=(a[0]==b[0] or ga) and (a[1]==b[1] or ha)
        else: ok=ga or ha
        if ok: E.append(frozenset((idx[a],idx[b])))
    return len(V),E
C5=cyc(5); t5=theta(5,C5)
print("theta(C5)=%.6f sqrt5=%.6f alpha=%d"%(t5,5**.5,alpha(5,C5)))
for kind in ['strong','or']:
    N,E=prod(C5,5,C5,5,kind); print(kind,"theta(C5 x C5)=%.5f (expect 5)"%theta(N,E))
import random; random.seed(3); maxdev=0; viol=[]
for t in range(25):
    n,m=random.randint(2,4),random.randint(2,4)
    G=[frozenset(e) for e in itertools.combinations(range(n),2) if random.random()<.5]
    H=[frozenset(e) for e in itertools.combinations(range(m),2) if random.random()<.5]
    tg,th=theta(n,G),theta(m,H)
    for kind in ['strong','or']:
        N,E=prod(G,n,H,m,kind); tp=theta(N,E); maxdev=max(maxdev,abs(tp-tg*th))
        if alpha(N,E)>tp+1e-4: viol.append(('alpha>theta',kind))
    # monotonicity: add an edge to G
    nonE=[frozenset(e) for e in itertools.combinations(range(n),2) if frozenset(e) not in G]
    if nonE:
        tg2=theta(n,G+[nonE[0]])
        if tg2>tg+1e-4: viol.append(('monotone',G))
print("max |theta(prod)-theta(G)theta(H)| over random pairs (strong and OR):",maxdev)
print("violations:",viol)
