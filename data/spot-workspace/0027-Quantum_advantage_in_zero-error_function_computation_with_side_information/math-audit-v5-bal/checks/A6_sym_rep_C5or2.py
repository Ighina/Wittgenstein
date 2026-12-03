"""Symmetric (Z5^2-circulant) representation search, standard convention for C5 v C5:
unit vectors phi(g) in C^r, phi(g) _|_ phi(h) whenever g,h ADJACENT in C5 v C5
(equivalently paper-convention rep of complement = C5bar x C5bar ~ C5 x C5).
Gram F(g-h) = sum_k p_k chi_k(g-h), p_k >= 0, sum p_k = 1, rank = |supp p|.
LP over each support of size r."""
import itertools, numpy as np
from scipy.optimize import linprog
D = list(itertools.product(range(5), range(5)))
N = [d for d in D if d[0] in (1, 4) or d[1] in (1, 4)]   # differences of adjacent pairs in C5 v C5
w = np.exp(2j*np.pi/5)
def chi(k, d): return w**(k[0]*d[0] + k[1]*d[1])
for r in (5,):
    found = None
    for supp in itertools.combinations(D, r):
        A = np.array([[chi(k, d) for k in supp] for d in N])
        Aeq = np.vstack([A.real, A.imag, np.ones((1, r))]); beq = np.r_[np.zeros(2*len(N)), 1]
        res = linprog(np.zeros(r), A_eq=Aeq, b_eq=beq, bounds=[(0, None)]*r, method="highs")
        if res.status == 0:
            found = (supp, res.x); break
    print("r =", r, "symmetric rep found:", found is not None, found if found else "")
    if found:
        supp, p = found
        Phi = np.array([[np.sqrt(pk)*np.conj(chi(k, g)) for k, pk in zip(supp, p)] for g in D])
        err = max(abs(Phi[i].conj() @ Phi[j]) for i, j in itertools.combinations(range(25), 2)
                  if tuple((a-b) % 5 for a, b in zip(D[i], D[j])) in N)
        print("  explicit check: max |<phi(g),phi(h)>| over adjacent pairs =", err,
              " norms:", np.allclose(np.linalg.norm(Phi, axis=1), 1))
        break
