"""Numerical search: paper-convention orthogonal representation of C5 x C5 (strong) in C^d,
i.e. unit vectors with phi(u) _|_ phi(v) whenever u != v are NON-adjacent in C5 x C5."""
import itertools, numpy as np
from scipy.optimize import minimize
def c5(a, b): return (a - b) % 5 in (1, 4)
V = list(itertools.product(range(5), range(5)))
strong = lambda u, v: all(u[i] == v[i] or c5(u[i], v[i]) for i in range(2))
P = [(i, j) for i, j in itertools.combinations(range(25), 2) if not strong(V[i], V[j])]
I = np.array([p[0] for p in P]); J = np.array([p[1] for p in P])
def loss(x, d):
    z = (x[:25*d] + 1j*x[25*d:]).reshape(25, d)
    z = z / np.linalg.norm(z, axis=1, keepdims=True)
    return np.sum(np.abs(np.sum(z[I].conj()*z[J], axis=1))**2)
rng = np.random.default_rng(0)
import sys
for d in map(int, sys.argv[1:]):
    best = min(minimize(loss, rng.normal(size=50*d), args=(d,), method="L-BFGS-B",
                        options={"maxiter": 20000}).fun for _ in range(30))
    print("d =", d, " best residual =", best)
