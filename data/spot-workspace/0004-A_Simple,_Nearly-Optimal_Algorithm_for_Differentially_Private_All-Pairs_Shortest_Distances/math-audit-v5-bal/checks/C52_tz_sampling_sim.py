# Simulate Algorithm 2 sampling for k=3 (only level i=1 in [k-2]) for ONE vertex u whose
# distance ranking is the identity (vertex id = rank; any graph with distinct distances from u).
# A^r_2 = 1 uniform vertex; A^r_1 = A^r_2 + (n^{1/3}-1) others; A_2 = U_r A^r_2.
# Failure of Lemma 4.5 at (u, r): w = closest of A^r_1, and d(u, A_2) > d(u, A^r_1 - {w}).
import numpy as np, math, sys
rng = np.random.default_rng(1)
def run(n, base, trials):
    a = round(n ** (1/3)); t = math.ceil(100 * n ** (1/3) * math.log(n, base))
    fails_any = 0; counts = []
    for _ in range(trials):
        s = rng.integers(n, size=t)               # A^r_2, r in [t]
        Rmin = s.min()                             # d(u, A_2) rank (A_2 = set of s)
        others = rng.integers(n, size=(t, a - 1)) # A^r_1 - A^r_2 (duplicates negligible)
        allr = np.concatenate([s[:, None], others], axis=1)
        two = np.partition(allr, 1, axis=1)[:, :2]
        m2 = two[:, 1]                             # rank of closest in A^r_1 - {w}
        f = int((Rmin > m2).sum())
        counts.append(f); fails_any += f > 0
    return a, t, fails_any / trials, np.mean(counts)
for n, base, tr in [(10**6, math.e, 200), (10**6, 2, 100), (125**3, math.e, 100)]:
    a, t, p, m = run(n, base, tr)
    prod = (1 - 1/(2*a)) ** ((t/4) * 1)   # paper's product bound with |A_2| >= t/4 * n^{0}
    print(f"n={n} base={'e' if base!=2 else 2} |A^r_1|={a} t={t}: "
          f"P[some r fails for this u]~{p:.3f}, mean #failing r={m:.2f}; "
          f"paper per-r bound (1-1/(2a))^(t/4)={prod:.2e}; Lemma 4.5 claims failure <= 1/n^2={1/n**2:.1e}")
