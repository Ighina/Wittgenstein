# Counterexample to Lemma 3.1: complete graph K_n, all true weights 0 (non-negative, legal).
# True t-hop distance d^{(t)}(u,v) = 0 for every pair. Noisy graph: w~ = Lap(1/eps) per edge.
# Noisy t-hop SIMPLE-path distance <= weight of a greedy simple path u -> ... -> v with t hops,
# so error |d~ - d| >= -(greedy path noise). Compare with sqrt(t)*log(n/gamma)/eps.
import numpy as np
rng = np.random.default_rng(0)
eps, gamma = 1.0, 0.5
def greedy(n, t):
    W = rng.laplace(0, 1/eps, size=(n, n)); W = np.triu(W, 1); W = W + W.T
    u, v = 0, 1; cur = u; used = {u, v}; tot = 0.0
    for _ in range(t - 1):
        cand = [x for x in range(n) if x not in used]
        x = min(cand, key=lambda y: W[cur, y]); tot += W[cur, x]; used.add(x); cur = x
    return tot + W[cur, v]
for n in [400]:
    for t in [4, 16, 64, 128]:
        vals = [greedy(n, t) for _ in range(20)]
        err = -np.median(vals)          # lower bound on |d~^{(t)}(u,v) - 0|
        claim = np.sqrt(t)*np.log(n/gamma)/eps
        print(f"n={n} t={t:4d}  error>= {err:8.2f}  sqrt(t)log(n/g)/eps={claim:7.2f}  ratio={err/claim:5.2f}  t*ln(n)/eps={t*np.log(n):8.1f}")
