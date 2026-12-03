# C56: real subspace L of (C^{2n}, omega) with omega|_{LxL}=0 (complex-valued) and dim_R L = 2n is i-invariant.
import numpy as np
rng = np.random.default_rng(0)
def J(n):
    Z = np.zeros((n,n)); I = np.eye(n)
    return np.block([[Z, I], [-I, Z]]).astype(complex)
def realify(v):  # C^{m} -> R^{2m}
    return np.concatenate([v.real, v.imag])
def complexify(x):
    m = len(x)//2; return x[:m] + 1j*x[m:]
def null_space(A, tol=1e-9):
    u, s, vh = np.linalg.svd(A); r = (s > tol).sum(); return vh[r:].T
def trial(n):
    m = 2*n; Om = J(n)
    # random symplectic change of basis to avoid special position: omega(u,v)=u^T Om v
    basis = []
    while True:
        # real constraints: Re and Im of omega(x, u_j) = 0 for all chosen u_j
        rows = []
        for u in basis:
            w = Om @ u  # omega(x,u) = x^T Om u = x . w
            # x = a + i b ; x.w = (a.wr - b.wi) + i(a.wi + b.wr)
            rows.append(np.concatenate([w.real, -w.imag]))
            rows.append(np.concatenate([w.imag, w.real]))
        A = np.array(rows) if rows else np.zeros((0, 2*m))
        N = null_space(A) if rows else np.eye(2*m)
        # remove span of already chosen
        if basis:
            B = np.array([realify(u) for u in basis]).T
            P = N - B @ np.linalg.lstsq(B, N, rcond=None)[0]
            if np.linalg.matrix_rank(P, 1e-8) == 0: break
        x = N @ rng.standard_normal(N.shape[1])
        if basis:
            x = x - B @ np.linalg.lstsq(B, x, rcond=None)[0]
            if np.linalg.norm(x) < 1e-8: break
        basis.append(complexify(x))
    B = np.array([realify(u) for u in basis]).T
    dimL = np.linalg.matrix_rank(B, 1e-8)
    iB = np.array([realify(1j*u) for u in basis]).T
    inv = np.linalg.matrix_rank(np.hstack([B, iB]), 1e-8) == dimL
    return dimL, inv
for n in [1, 2, 3, 4]:
    res = [trial(n) for _ in range(20)]
    print(f"n={n}: maximal isotropic real dims {set(r[0] for r in res)} (=2n={2*n}); all i-invariant: {all(r[1] for r in res)}")
# Alternate reading: Lagrangian for Re(omega) only. n=1, L = span_R(e1, i e2)
Om = J(1); e1 = np.array([1,0],complex); e2 = np.array([0,1],complex)
L = [e1, 1j*e2]
print("Re-omega reading: omega(e1, i e2) =", e1 @ Om @ (1j*e2), "-> Re part 0, so L is Re(omega)-Lagrangian;",
      "i*e1 in L?", np.linalg.matrix_rank(np.array([realify(e1), realify(1j*e2), realify(1j*e1)]).T) == 2)
