# quantile q_{1-gamma} of |sum of t iid Lap(1)| divided by sqrt(t)*ln(1/gamma)
import numpy as np
rng=np.random.default_rng(0)
for t in [1,2,5,20,100]:
    X=rng.laplace(size=(200000,t)).sum(1); A=np.abs(X)
    r=[np.quantile(A,1-g)/(np.sqrt(t)*np.log(1/g)) for g in [0.99,0.9,0.5,0.1,0.01,1e-3,1e-4]]
    print(t,[round(v,3) for v in r])
