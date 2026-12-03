"""Counterexample check for Theorem 2.1 / Lemma 4.5.

Setting: d = 1, D = (0, L), J_1 ~ N(0, 1) (symmetric density, finite variance,
integrable characteristic function, so every hypothesis of Condition 4.1 and
Lemma 4.3 holds).  K f(x) = int_D j(y - x) f(y) dy on L^2(D).
int_D A(x, n, D) dx = <K^n 1, 1>, so Q(t) = e^{-rt} <e^{rtK} 1, 1>.
Paper: lambda_1 = r (1 - alpha), alpha = <K1,1>/|D|.
Truth: -log Q(t)/t -> r (1 - mu_1), mu_1 = top eigenvalue of K.
Also: the conditional probability of Lemma 4.5,
P_x(S_{n+1} in D | S_1..S_n in D) = (K^{n+1}1)(x)/(K^n 1)(x) -> mu_1, not alpha.
"""
import numpy as np
from scipy.stats import norm

r = 1.0
for L in [1.0, 3.0, 6.0]:
    m = 400
    xg, wg = np.polynomial.legendre.leggauss(m)
    x = (xg + 1) * L / 2
    w = wg * L / 2
    Kmat = norm.pdf(x[:, None] - x[None, :])
    alpha = float(w @ (Kmat @ w)) / L
    S = np.sqrt(w)[:, None] * Kmat * np.sqrt(w)[None, :]
    ev = np.linalg.eigvalsh(S)
    mu1 = ev[-1]
    # K1(x) non-constant -> mu1 > alpha strictly (Rayleigh equality case)
    K1 = Kmat @ w
    # conditional probabilities at x = L/2 (nearest node)
    i = np.argmin(abs(x - L / 2))
    f = np.ones(m)
    ratios = []
    for n in range(1, 61):
        g = Kmat @ (w * f)
        ratios.append(g[i] / f[i])
        f = g
    # Q(t) via spectral decomposition of S
    evals, V = np.linalg.eigh(S)
    c = V.T @ np.sqrt(w)  # coefficients of 1_D
    for t in [50.0, 200.0]:
        logQ = np.log(np.sum(np.exp(-r * t * (1 - evals)) * c ** 2))
        print(f"L={L} t={t}: -logQ/t = {-logQ / t:.6f}")
    print(f"L={L}: alpha={alpha:.6f}  mu1={mu1:.6f}  r(1-alpha)={r*(1-alpha):.6f}  "
          f"r(1-mu1)={r*(1-mu1):.6f}")
    print(f"   K1 on D ranges over [{K1.min():.4f}, {K1.max():.4f}]")
    print(f"   P_x(S_(n+1) in D | path in D), x=L/2, n=1,5,20,60: "
          f"{ratios[0]:.6f} {ratios[4]:.6f} {ratios[19]:.6f} {ratios[59]:.6f}")
