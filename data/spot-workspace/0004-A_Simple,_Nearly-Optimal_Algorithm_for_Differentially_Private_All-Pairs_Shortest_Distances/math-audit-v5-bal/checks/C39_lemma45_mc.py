"""(a) Monte-Carlo validation of the exact formula of C39_lemma45_exact.py on a direct
simulation of Algorithm 2's sampling (with a reduced t so failures are observable);
(b) exact failure probability with the paper's t for larger n (terms truncated where
negligible, truncation bound printed)."""
import random, math
from mpmath import mp, mpf, binomial, log, ceil
mp.dps = 50

def exact(n, m, mp_, t, smax=None):
    Cnm = binomial(n, m); Cnmp = binomial(n, mp_)
    p_not_in = binomial(m - 2, mp_) / binomial(m, mp_)
    tot = mpf(0); smax = smax or (n - m + 2)
    for s in range(2, smax + 1):
        tot += (s - 1) * binomial(n - s, m - 2) / Cnm * p_not_in * (binomial(n - s, mp_) / Cnmp) ** (t - 1)
    return tot

def simulate(n, k, i, t, trials, rng):
    sizes = {j: round(n ** (1 - (j + 1) / k)) for j in range(1, k)}
    fails = 0
    V = list(range(1, n + 1))  # position = O_u
    for _ in range(trials):
        Ai1 = set(); Ari = None
        for r in range(t):
            A = {rng.randrange(1, n + 1)}           # A^r_{k-1}
            levels = {k - 1: set(A)}
            for j in range(k - 2, 0, -1):
                need = sizes[j] - sizes[j + 1]
                pool = [v for v in V if v not in A] if need > 0 else []
                A = A | set(rng.sample(pool, need))
                levels[j] = set(A)
            Ai1 |= levels[i + 1]
            if r == 0: Ari = levels[i]
        s2 = sorted(Ari)[1]
        if min(Ai1) > s2: fails += 1
    return fails / trials

rng = random.Random(1)
n, k, i, t = 64, 3, 1, 6
print("validation n=64 k=3 i=1 t=6: exact", mp.nstr(exact(64, 4, 1, t), 6),
      " MC", simulate(n, k, i, t, 40000, rng))
n, k, i, t = 81, 4, 1, 3   # 81^(1/4)=3 : |A^r_1|=9, |A^r_2|=3
print("validation n=81 k=4 i=1 t=3: exact", mp.nstr(exact(81, 9, 3, t), 6),
      " MC", simulate(n, k, i, t, 40000, rng))

for (n, k, i) in [(2**18, 3, 1), (2**21, 3, 1), (2**16, 4, 2)]:
    m = round(n ** (1 - (i + 1) / k)); mp_ = round(n ** (1 - (i + 2) / k))
    for name, lg in [("ln", lambda x: log(x)), ("log2", lambda x: log(x, 2))]:
        t = int(ceil(100 * mpf(n) ** (mpf(1) / k) * lg(n)))
        smax = min(n - m + 2, 40 * n // m)
        f = exact(n, m, mp_, t, smax)
        # tail bound: P[s2 > smax] * 1
        tail = sum((s - 1) * binomial(n - s, m - 2) / binomial(n, m) for s in range(smax + 1, min(smax + 1, n - m + 3)))
        N = t * mp_; approx = (mpf(m) / (m + N)) ** 2
        print(f"{name:4s} n=2^{int(math.log2(n))} k={k} i={i} m={m} m'={mp_} t={t}: P[fail] >= {mp.nstr(f,6)}"
              f"  (heuristic (m/(m+N))^2={mp.nstr(approx,4)})  1/n^2={mp.nstr(mpf(1)/n**2,4)}  ratio={mp.nstr(f*n**2,5)}")
