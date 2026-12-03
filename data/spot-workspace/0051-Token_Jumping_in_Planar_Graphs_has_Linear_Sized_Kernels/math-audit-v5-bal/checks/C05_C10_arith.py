# C05 pigeonhole: 4 colour classes partition S, |S|>=4k => some class >= k (exhaustive small)
from itertools import product
ok = True
for k in range(0, 6):
    for extra in range(0, 4):
        n = 4*k + extra
        for sizes in product(range(n+1), repeat=3):
            if sum(sizes) <= n:
                s = list(sizes) + [n - sum(sizes)]
                if max(s) < k: ok = False; print("CE", k, s)
print("C05 pigeonhole ok:", ok)
# C10: x <= 2k => 2*(2x) <= 4*(2k);  C02: |A u B| <= |A|+|B|
print("C10 ok:", all(2*(2*x) <= 4*(2*k) for k in range(50) for x in range(2*k+1)))
import itertools
print("C02 ok:", all(len(set(A)|set(B)) <= 2*k for k in range(4) for A in itertools.combinations(range(7),k) for B in itertools.combinations(range(7),k)))
