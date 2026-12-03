# numeric search: orthogonal rep (adjacent -> orthogonal, i.e. xi_paper of the complement) in C^d
import itertools, numpy as np
from scipy.optimize import minimize
Z5=range(5); V=list(itertools.product(Z5,Z5)); idx={v:i for i,v in enumerate(V)}
adj=lambda a,b:(a-b)%5 in (1,4)
def edges(kind):
    E=[]
    for a,b in itertools.combinations(V,2):
        if kind=='or' and (adj(a[0],b[0]) or adj(a[1],b[1])): E.append((idx[a],idx[b]))
        if kind=='strong' and ((a[0]==b[0] or adj(a[0],b[0])) and (a[1]==b[1] or adj(a[1],b[1]))): E.append((idx[a],idx[b]))
    return np.array(E)
def search(E,d,trials=30,seed=0):
    rng=np.random.default_rng(seed); n=25; best=1e9
    def f(x):
        U=(x[:n*d]+1j*x[n*d:]).reshape(n,d); U=U/np.linalg.norm(U,axis=1,keepdims=True)
        G=U.conj()@U.T; return float(np.sum(np.abs(G[E[:,0],E[:,1]])**2))
    for t in range(trials):
        r=minimize(f,rng.standard_normal(2*n*d),method='L-BFGS-B',options={'maxiter':5000})
        best=min(best,r.fun)
        if best<1e-12: break
    return best
for kind in ['strong','or']:
    E=edges(kind)
    for d in [5,6]:
        print(kind, "orthogonal on edges, d=",d," min residual:",search(E,d))
