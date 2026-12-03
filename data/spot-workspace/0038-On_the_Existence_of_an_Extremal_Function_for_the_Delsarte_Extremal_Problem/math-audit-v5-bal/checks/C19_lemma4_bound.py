# Lemma 4 check on finite cyclic groups Z_N (counting Haar measure) with random PD f,
# and on R with f(x)=exp(-x^2/2), cos(x) and mixtures.
import numpy as np
rng=np.random.default_rng(0)
worst=-1e9
for trial in range(3000):
    N=int(rng.integers(1,30))
    mu=rng.random(N)*(rng.random(N)<0.6)   # nonnegative spectral measure
    if mu.sum()==0: mu[0]=1
    x=np.arange(N)
    f=np.array([np.sum(mu*np.exp(2j*np.pi*np.arange(N)*t/N)) for t in x])  # PD, complex
    # random symmetric V containing 0
    r=int(rng.integers(0,N//2+1)); V=sorted(set([(s)%N for s in range(-r,r+1)]))
    lam=len(V)
    conv=np.array([sum(f[(t-y)%N] for y in V)/lam for t in x])
    lhs=np.max(np.abs(f-conv)**2)
    rhs=2*f[0].real/lam*sum(f[0].real-f[v].real for v in V)
    worst=max(worst,lhs-rhs)
print("Z_N: max(lhs-rhs) =",worst)
# R
from scipy.integrate import quad
for name,F in [("gauss",lambda t:np.exp(-t*t/2)),("cos",np.cos),("mix",lambda t:0.3*np.cos(3*t)+0.7*np.exp(-t*t))]:
    w=-1e9
    for a in [0.1,0.5,1,2,4]:
        rhs=2*F(0)/(2*a)*quad(lambda g:F(0)-F(g),-a,a)[0]
        for xx in np.linspace(-6,6,61):
            c=quad(lambda y:F(xx-y),-a,a)[0]/(2*a)
            w=max(w,abs(F(xx)-c)**2-rhs)
    print(name,"max(lhs-rhs) =",w)
