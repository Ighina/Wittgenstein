# C16: f integrable, f<=0 off H  => int_G f <= int_H f   (discrete measure-space instances)
import numpy as np
rng=np.random.default_rng(1); bad=0
for _ in range(20000):
    n=rng.integers(1,8); w=rng.random(n); f=rng.normal(size=n); H=rng.random(n)<0.5
    f[~H]=-np.abs(f[~H])
    if (w*f).sum() > (w*f)[H].sum()+1e-12: bad+=1
print("C16 violations:",bad)
