# X_t = S_{N_t}: P(X_t = 0) >= P(N_t=0) = e^{-rt} > 0, so X_t has no Lebesgue density.
import numpy as np
rng=np.random.default_rng(0); r,t,M=1.0,1.0,10**6
N=rng.poisson(r*t,M)
X=np.array([rng.standard_normal(k).sum() if k else 0.0 for k in N[:200000]])
print("empirical P(X_t==0) =",np.mean(X==0.0)," e^{-rt} =",np.exp(-r*t))
