"""C41 (pure inequality): 1-(1-1/(2m))^{(t/4) n^{1-(i+2)/k}} >= 1-n^{-7}, m=n^{1-(i+1)/k},
t=ceil(100 n^{1/k} log n); log = ln and log2. Also: the positive correlation that breaks the
first inequality '>= 1-(1-1/(2m))^{|A_{i+1}|}' (independence across v in A_{i+1})."""
from mpmath import mp, mpf, log, ceil
mp.dps = 40
worst = mpf(0)
for lg in (lambda x: log(x), lambda x: log(x, 2)):
    for n in [2**e for e in range(2, 40)] + [10**e for e in range(1, 12)]:
        n = mpf(n)
        K = int(mp.floor(log(n) / log(2)))
        for k in range(3, K + 1):
            for i in range(1, k - 1):
                m = n ** (1 - mpf(i + 1) / k); t = ceil(100 * n ** (mpf(1) / k) * lg(n))
                val = (1 - 1 / (2 * m)) ** ((t / 4) * n ** (1 - mpf(i + 2) / k)) * n**7
                worst = max(worst, val)
print("max over grid of (1-1/(2m))^{...} * n^7 =", mp.nstr(worst, 5), "(<=1 means the arithmetic step holds)")
