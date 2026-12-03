"""C42: t*k <= (100/log 2) n^{1/k} log^2 n with t = ceil(100 n^{1/k} log n), k <= floor(log n/log 2)."""
import math
cnt = 0
for n in range(4, 5000):
    for k in range(2, int(math.floor(math.log(n) / math.log(2))) + 1):
        t = math.ceil(100 * n ** (1 / k) * math.log(n))
        rhs = 100 / math.log(2) * n ** (1 / k) * math.log(n) ** 2
        if t * k > rhs + 1e-9:
            cnt += 1
            if cnt <= 5: print(f"n={n} k={k} t={t} t*k={t*k} rhs={rhs:.4f}")
print("violations (natural log), n<5000:", cnt)
n, k = 4, 2
print("n=4,k=2:", math.ceil(100*2*math.log(4))*2, "vs", 100/math.log(2)*2*math.log(4)**2)
# 'sufficiently large' threshold for (100/log2) n^{1/k} log^2 n <= n^3 with k=2
for n in range(2, 100):
    if 100/math.log(2)*n**0.5*math.log(n)**2 <= n**3:
        print("first n with RHS<=n^3 at k=2:", n); break
# base-2 reading: log = log2, so log(2) = 1
cnt2 = 0
for n in range(4, 20000):
    for k in range(2, int(math.floor(math.log2(n))) + 1):
        t = math.ceil(100 * n ** (1 / k) * math.log2(n))
        if t * k > 100 * n ** (1 / k) * math.log2(n) ** 2 + 1e-7:
            cnt2 += 1
            if cnt2 <= 3: print("log2 violation", n, k, t * k, 100 * n ** (1 / k) * math.log2(n) ** 2)
print("violations (log2), n<20000:", cnt2)
