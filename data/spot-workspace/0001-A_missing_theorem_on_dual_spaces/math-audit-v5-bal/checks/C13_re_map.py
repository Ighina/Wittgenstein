# Check: for complex normed Y (C^n with l1/linf/l2 norms), psi -> Re psi is a real-linear isometry
# Y* -> (Y_r)^dagger with inverse phi -> phi(x) - i phi(ix) (paper l.56, l.67).
import numpy as np
rng = np.random.default_rng(0)
def norms(p):
    if p == 1:  return lambda v: np.abs(v).sum()
    if p == 2:  return lambda v: np.sqrt((np.abs(v)**2).sum())
    return lambda v: np.abs(v).max()
def dual_norm_complex(a, p):   # psi(x)=a.x, dual norm of p-norm on C^n
    q = {1: np.inf, 2: 2, np.inf: 1}[p]
    return norms(q)(a)
def real_dual_norm_by_sampling(f, nrm, n, N=200000):
    best = 0
    X = rng.normal(size=(N, n)) + 1j*rng.normal(size=(N, n))
    for x in X[:N]:
        pass
    vals = np.array([f(x)/nrm(x) for x in X[:20000]])
    return vals.max()
maxerr = 0
for p in (1, 2, np.inf):
    nrm = norms(p)
    for trial in range(20):
        n = rng.integers(1, 4)
        a = rng.normal(size=n) + 1j*rng.normal(size=n)
        psi = lambda x: a @ x
        phi = lambda x: (a @ x).real                       # Re psi, real functional on Y_r
        tilde = lambda x: phi(x) - 1j*phi(1j*x)            # inverse formula
        for _ in range(5):
            x = rng.normal(size=n) + 1j*rng.normal(size=n)
            maxerr = max(maxerr, abs(tilde(x) - psi(x)), abs(tilde(1j*x) - 1j*tilde(x)))
        # norm: sup Re psi(x)/||x|| over x; rotate optimiser of |psi| -> exact equality
        cn = dual_norm_complex(a, p)
        rn = real_dual_norm_by_sampling(phi, nrm, n)
        assert rn <= cn + 1e-9, (p, rn, cn)
        print(f"p={p} n={n} ||psi||={cn:.5f} sampled ||Re psi||={rn:.5f} ratio={rn/cn:.4f}")
print("max identity residual", maxerr)
# exact attainment: take x0 with |psi(x0)| = ||psi|| ||x0||, rotate x = e^{-i arg psi(x0)} x0
worst = 0
for p in (1, 2, np.inf):
    nrm = norms(p)
    for _ in range(200):
        n = rng.integers(1, 5); a = rng.normal(size=n) + 1j*rng.normal(size=n)
        if p == np.inf: x0 = np.conj(a)/np.abs(a)
        elif p == 2: x0 = np.conj(a)
        else:
            k = np.argmax(np.abs(a)); x0 = np.zeros(n, complex); x0[k] = 1
        x = np.exp(-1j*np.angle(a @ x0)) * x0
        worst = max(worst, abs((a @ x).real/nrm(x) - dual_norm_complex(a, p)))
print("max |Re psi(rotated x0)|/||x0|| - ||psi|| :", worst)
