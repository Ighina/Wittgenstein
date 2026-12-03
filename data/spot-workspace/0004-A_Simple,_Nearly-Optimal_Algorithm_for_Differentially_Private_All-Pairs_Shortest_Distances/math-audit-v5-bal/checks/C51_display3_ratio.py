# Cor 4.1 at eps' = eps/(t k), gamma' = gamma/(t k): error = C * log^1.5 n * log(n/gamma') / eps'
#   = C * t k * log^1.5 n * log(n t k / gamma) / eps.
# Display (3) RHS: k n^{1/k} log^{2.5} n log k log(1/gamma) / eps.  Ratio must be bounded for (3).
import math
for k in [2, 3]:
    for n in [10**3, 10**6, 10**12, 10**24, 10**48]:
        g = 0.5
        t = math.ceil(100 * n ** (1/k) * math.log(n))
        lhs = t * k * math.log(n) ** 1.5 * math.log(n * t * k / g)
        line1 = k * n ** (1/k) * math.log(n) ** 1.5 * math.log(n * t * k / g)
        rhs = k * n ** (1/k) * math.log(n) ** 2.5 * math.log(k) * math.log(1 / g)
        print(f"k={k} n=1e{round(math.log10(n))}: (true Cor4.1 bound)/(line1)={lhs/line1:.1f}  (true)/(line2 RHS)={lhs/rhs:.1f}")
# Lower bound on actual error: Sealfon leaf-level releases are independent Lap(b), b = log(n) t k/eps;
# max of ~n/2 iid |Lap(b)| ~ b log(n/2) = t k log n log(n/2)/eps ~ 100 k n^{1/k} log^3 n/eps.
k, g = 2, 0.5
for n in [10**6, 10**12, 10**24, 10**48]:
    t = math.ceil(100 * n ** (1/k) * math.log(n)); b = math.log(n) * t * k
    typical_max = b * math.log(n / 2)
    rhs = k * n ** (1/k) * math.log(n) ** 2.5 * math.log(k) * math.log(1 / g)
    print(f"n=1e{round(math.log10(n))}: typical max leaf noise / display-(3) RHS = {typical_max/rhs:.0f} (grows ~ sqrt(log n))")
