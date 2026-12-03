"""Exact failure probability of the Lemma 4.5 event for one fixed (u, i, r).
Model = Algorithm 2 as described at l.216: per iteration r, A^r_{k-1} is one uniform
vertex, A^r_i = A^r_{i+1} + uniform sample of n^{1-(i+1)/k}-n^{1-(i+2)/k} vertices of
V - A^r_{i+1}; iterations independent; A_{i+1} = U_r A^r_{i+1}.
Graph: path u=v1-v2-...-vn with unit weights, so d(u, v_j) = j-1 are distinct and
O_u(v_j) = j.  w = closest vertex of A^r_i (position s1), second closest at s2.
Event E: d(u, p_{i+1}(u)) <= d(u, A^r_i - {w})  <=>  A_{i+1} meets positions {1..s2}.
Fail(E) <=> s1,s2 not in A^r_{i+1} and no other iteration's A^{r'}_{i+1} meets {1..s2}.
By exchangeability A^r_i is a uniform m-subset and A^r_{i+1} a uniform m'-subset of it.
"""
from mpmath import mp, mpf, binomial, log, ceil, nsum
mp.dps = 60

def fail_prob(n, k, i, logf):
    m = round(n ** (1 - (i + 1) / k)); mp_ = round(n ** (1 - (i + 2) / k))
    assert abs(m - n ** (1 - (i + 1) / k)) < 1e-9 and abs(mp_ - n ** (1 - (i + 2) / k)) < 1e-9
    t = int(ceil(100 * mpf(n) ** (mpf(1) / k) * logf(n)))
    Cnm = binomial(n, m); Cnmp = binomial(n, mp_)
    p_not_in = binomial(m - 2, mp_) / binomial(m, mp_)  # s1,s2 notin A^r_{i+1}
    tot = mpf(0)
    for s in range(2, n - m + 3):
        ps2 = (s - 1) * binomial(n - s, m - 2) / Cnm  # P[second smallest = s]
        miss = binomial(n - s, mp_) / Cnmp            # one other iteration misses {1..s}
        tot += ps2 * p_not_in * miss ** (t - 1)
    return m, mp_, t, tot

for logname, logf in [("ln", lambda x: log(x)), ("log2", lambda x: log(x, 2))]:
    for (n, k, i) in [(64, 3, 1), (512, 3, 1), (4096, 3, 1), (4096, 4, 1), (4096, 4, 2), (32768, 3, 1)]:
        m, mp_, t, f = fail_prob(n, k, i, logf)
        print(f"{logname:4s} n={n:6d} k={k} i={i} |A^r_i|={m:4d} |A^r_i+1|={mp_:3d} t={t:7d}  "
              f"P[fail]={mp.nstr(f, 6):>12s}   1/n^2={mp.nstr(mpf(1)/n**2, 6):>10s}  ratio={mp.nstr(f*n**2, 6)}")
