# Lemma 3.1 claims max|d~(t) - d(t)| = O(sqrt(t) log(n/gamma)/eps) for input perturbation.
# Layered graph: u -> layer1 -> ... -> layer t -> v, k vertices per layer, complete bipartite between
# consecutive layers, all weights 1. True (t+1)-hop distance = t+1. Noisy (t+1)-hop distance on Lap(1/eps) noise.
import numpy as np
rng=np.random.default_rng(0)
eps=1.0; gamma=0.5
for t in [4,8,16,32,64,128]:
    k=t; n=t*k+2; H=t+1
    errs=[]
    for rep in range(20):
        dist=1+rng.laplace(0,1/eps,size=k)           # u -> layer1
        for _ in range(t-1):
            W=1+rng.laplace(0,1/eps,size=(k,k))
            dist=(dist[:,None]+W).min(axis=0)
        dist=(dist+1+rng.laplace(0,1/eps,size=k)).min()  # layer t -> v
        errs.append(H-dist)
    e=np.median(errs)
    print("t=%4d k=%4d n=%6d  median error=%8.2f  sqrt(H)*log(n/g)=%7.2f  ratio=%.3f  ratio/sqrt(t)=%.3f"
          %(t,k,n,e,np.sqrt(H)*np.log(n/gamma),e/(np.sqrt(H)*np.log(n/gamma)),e/(np.sqrt(H)*np.log(n/gamma))/np.sqrt(t)))
