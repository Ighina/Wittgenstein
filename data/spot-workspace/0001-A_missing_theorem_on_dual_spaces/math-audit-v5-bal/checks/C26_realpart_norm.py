import numpy as np
rng=np.random.default_rng(0); worst=-1
for trial in range(20000):
    m,n=rng.integers(1,6,2)
    a=rng.standard_normal((m,n)); b=rng.standard_normal((m,n))*rng.choice([0.01,1,10])
    r=np.linalg.norm(a,2)/np.linalg.norm(a+1j*b,2); worst=max(worst,r)
print("max ||a||/||a+ib|| over 20000 random real pairs:", worst)
# also the 'Re' chain of C25: ||Re M|| <= ||M|| and ||M|| <= ||Re M|| + ||Im M||
