"""C46/C48: additive error implied by running Corollary 4.1 at eps/(tk) (pure) or
eps/(2 sqrt(2 tk log(2/delta))) (approx) on tk trees, with gamma/(tk) failure each.
Cor 4.1 error: log^{1.5} n * log(n/gamma')/eps'.  Compare to the claimed bounds."""
import math
def pure(n, k, g):
    t = math.ceil(100 * n**(1/k) * math.log(n)); T = t*k
    return T * math.log(n)**1.5 * math.log(n*T/g)
def claimed_pure(n, k, g):
    return k * n**(1/k) * math.log(n)**2.5 * math.log(k) * math.log(1/g)
def approx(n, k, g, d):
    t = math.ceil(100 * n**(1/k) * math.log(n)); T = t*k
    return 2*math.sqrt(2*T*math.log(2/d)) * math.log(n)**1.5 * math.log(n*T/g)
def claimed_approx(n, k, g, d):
    return math.sqrt(k) * n**(1/(2*k)) * math.log(n)**2.5 * math.sqrt(math.log(2/d)) * math.log(k) * math.log(1/g)
for k in (2, 3):
    for e in (10, 20, 40, 80, 160, 320, 640):
        n = 2.0**e
        print(f"k={k} n=2^{e:3d}  pure: actual/claimed={pure(n,k,.5)/claimed_pure(n,k,.5):10.1f}"
              f"  (/log n -> {pure(n,k,.5)/claimed_pure(n,k,.5)/math.log(n):6.2f})"
              f"   approx: actual/claimed={approx(n,k,.5,.5)/claimed_approx(n,k,.5,.5):9.1f}"
              f"  (/sqrt(log n) -> {approx(n,k,.5,.5)/claimed_approx(n,k,.5,.5)/math.sqrt(math.log(n)):6.2f})")
