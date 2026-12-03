"""C40: (1/n) sum_{j=1}^n (1-j/n)^{m-1} >= int_{1/n}^1 (1-x)^{m-1}dx = (1-1/n)^m/m >= (1-m/n)/m >= 1/(2m)
for integers n,m>=1, 2m<=n. Exact rational check."""
from fractions import Fraction as F
bad = 0
for n in range(1, 120):
    for m in range(1, n // 2 + 1):
        S = sum(F(n - j, n) ** (m - 1) for j in range(1, n + 1)) / n
        I = F(n - 1, n) ** m / m
        if not (S >= I >= F(n - m, n) / m >= F(1, 2 * m)):
            bad += 1; print("FAIL", n, m)
print("checked n<120, all m<=n/2; failures:", bad)
