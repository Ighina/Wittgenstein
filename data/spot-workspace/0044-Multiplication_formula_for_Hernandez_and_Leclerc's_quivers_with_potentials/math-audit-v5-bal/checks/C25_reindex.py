# KR monomial (4.1) of W^{(i)}_{k, r-(2k-1)d_i} with b_i = 2 d_i vs Theorem 4.1 prefactor
from collections import Counter

bad = 0
n = 0
for d in (1, 2, 3):
    for k in range(0, 8):
        for r in range(-30, 1):
            start = r - (2 * k - 1) * d
            kr = Counter(start + j * 2 * d for j in range(k))          # (4.1), b_i = 2 d_i
            pref = Counter(r - (2 * s - 1) * d for s in range(1, k + 1))  # Thm 4.1 prefactor
            n += 1
            if kr != pref:
                bad += 1
            if r + d <= 0:  # (i,r) in V^-
                assert all(x <= 0 for x in pref)
print("instances", n, "mismatches", bad)
k, r, d = 2, 0, 1
print("b_i=d_i reading:", sorted(r - (2 * k - 1) * d + j * d for j in range(k)), "vs",
      sorted(r - (2 * s - 1) * d for s in range(1, k + 1)))
