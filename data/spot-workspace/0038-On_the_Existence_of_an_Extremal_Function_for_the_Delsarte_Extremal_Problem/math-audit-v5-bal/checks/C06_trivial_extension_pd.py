# Check: trivial extension of a positive definite function on a subgroup H of a finite abelian group G is PD on G.
import numpy as np, itertools
rng=np.random.default_rng(0)
worst=np.inf
cases=[(12,3),(12,4),(30,5),(8,2),(9,3)]  # G=Z_N, H = dZ_N
for N,d in cases:
    m=N//d  # |H|
    for trial in range(200):
        # PD on H=Z_m: phi(k)=sum_j a_j e^{2pi i jk/m}, a_j>=0 ; real-valued: symmetrize a_j=a_{-j}
        a=rng.random(m); a=(a+a[(-np.arange(m))%m])/2
        if trial%3==0: a[rng.random(m)<0.5]=0; a=(a+a[(-np.arange(m))%m])/2
        k=np.arange(m)
        phi=np.real(np.exp(2j*np.pi*np.outer(k,k)/m)@a)
        ext=np.array([phi[(x//d)%m] if x%d==0 else 0.0 for x in range(N)])
        M=np.array([[ext[(x-y)%N] for y in range(N)] for x in range(N)])
        ev=np.linalg.eigvalsh(M).min()
        worst=min(worst,ev)
    # also product group Z_4 x Z_6 with H = 2Z_4 x Z_6 (non-cyclic)
print("min eigenvalue of extension matrix over all trials:",worst)
# Z_4 x Z_6, H={0,2} x {0,3}
G=list(itertools.product(range(4),range(6)))
Hs=[(a,b) for a in (0,2) for b in (0,3)]
worst2=np.inf
for t in range(300):
    # PD on H ~ Z2xZ2 : phi = sum over characters with nonneg coeffs
    c=rng.random(4)
    chars=[(s,u) for s in (0,1) for u in (0,1)]
    def phi(h): return sum(cc*(-1)**(s*(h[0]//2)+u*(h[1]//3)) for cc,(s,u) in zip(c,chars))
    def ext(g): return phi(g) if g in Hs else 0.0
    M=np.array([[ext(((x[0]-y[0])%4,(x[1]-y[1])%6)) for y in G] for x in G])
    worst2=min(worst2,np.linalg.eigvalsh(M).min())
print("Z4xZ6 min eigenvalue:",worst2)
