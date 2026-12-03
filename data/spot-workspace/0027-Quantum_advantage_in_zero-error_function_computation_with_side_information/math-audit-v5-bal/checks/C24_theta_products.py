# Numerically check Lovasz theta (Lovasz convention: theta(G) >= alpha(G)) multiplicativity
# for strong and OR products, and the sandwich of Theorem 3 on small graphs.
# theta(G) = min lambda_max(A), A symmetric, A_ij = 1 if i==j or ij non-edge, free on edges.
import itertools, numpy as np
from scipy.optimize import minimize

def theta(n, E):
    E = sorted(set(tuple(sorted(e)) for e in E))
    if not E:
        return float(n)
    def build(t):
        A = np.ones((n, n))
        for k, (i, j) in enumerate(E):
            A[i, j] = A[j, i] = t[k]
        return A
    best = np.inf
    for beta in [20, 80, 300, 1500]:
        def obj(t):
            w, V = np.linalg.eigh(build(t))
            m = w.max(); p = np.exp(beta * (w - m)); s = p.sum()
            val = m + np.log(s) / beta
            g = np.zeros(len(E))
            P = (V * (p / s)) @ V.T
            for k, (i, j) in enumerate(E):
                g[k] = 2 * P[i, j]
            return val, g
        t0 = np.zeros(len(E)) if beta == 20 else res.x
        res = minimize(obj, t0, jac=True, method='L-BFGS-B', options={'maxiter': 5000})
    return np.linalg.eigvalsh(build(res.x)).max()

def strong(n1, E1, n2, E2):
    A1 = set(E1) | {(b, a) for a, b in E1}; A2 = set(E2) | {(b, a) for a, b in E2}
    V = list(itertools.product(range(n1), range(n2))); idx = {v: k for k, v in enumerate(V)}
    E = []
    for a, b in itertools.combinations(V, 2):
        if (a[0] == b[0] or (a[0], b[0]) in A1) and (a[1] == b[1] or (a[1], b[1]) in A2):
            E.append((idx[a], idx[b]))
    return len(V), E

def orp(n1, E1, n2, E2):
    A1 = set(E1) | {(b, a) for a, b in E1}; A2 = set(E2) | {(b, a) for a, b in E2}
    V = list(itertools.product(range(n1), range(n2))); idx = {v: k for k, v in enumerate(V)}
    E = [(idx[a], idx[b]) for a, b in itertools.combinations(V, 2)
         if (a[0], b[0]) in A1 or (a[1], b[1]) in A2]
    return len(V), E

graphs = {
    'C5': (5, [(i, (i + 1) % 5) for i in range(5)]),
    'P3': (3, [(0, 1), (1, 2)]),
    'star3+iso': (5, [(0, 1), (0, 2), (0, 3)]),
    'paw': (4, [(0, 1), (1, 2), (0, 2), (2, 3)]),
}
for name, (n, E) in graphs.items():
    t = theta(n, E)
    ts = theta(*strong(n, E, n, E)); to = theta(*orp(n, E, n, E))
    print(f"{name}: theta={t:.5f} theta^2={t*t:.5f} theta(strong^2)={ts:.5f} theta(OR^2)={to:.5f}")
