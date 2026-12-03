# C23: can MLR (0.69,0.16), RF (0.82,0.14), ANN (0.89,0.10) come from ONE
# 21-compound training response vector?
#
# Under R2 = 1 - SSres/SStot and RMSE = sqrt(SSres/d):
#   SSres = d*RMSE^2 ,  SStot = SSres/(1-R2) ,  sd_pop = sqrt(SStot/n)
#   => sd_pop = RMSE * sqrt(d/n) / sqrt(1-R2)
# With d = n this is RMSE/sqrt(1-R2).  Using the (n-1) sample sd instead
# multiplies ALL three by the same sqrt(n/(n-1)), so intersection/disjointness
# is invariant to that convention.
from fractions import Fraction as F
import math
import itertools

n = 21
MODELS = {"MLR": (0.69, 0.16, 5), "RF": (0.82, 0.14, 4), "ANN": (0.89, 0.10, 4)}
H = 0.005  # half-width of the rounding box of every 2-decimal report


def sd_interval(r2, rmse, d=n, half=H):
    """interval of sd_pop compatible with (r2 +- half, rmse +- half)"""
    lo = (rmse - half) * math.sqrt(d / n) / math.sqrt(1 - (r2 - half))
    hi = (rmse + half) * math.sqrt(d / n) / math.sqrt(1 - (r2 + half))
    return lo, hi


def inter(a, b):
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    return (lo, hi) if lo <= hi else None


print("=== 1. point values, d = n = 21, standard R2 ===")
for k, (r2, rmse, p) in MODELS.items():
    print(f"  {k}: sd = {rmse}/sqrt(1-{r2}) = {rmse/math.sqrt(1-r2):.5f}")

print("\n=== 2. honest rounding intervals (+-0.005 on BOTH reported decimals) ===")
iv = {k: sd_interval(r2, rmse) for k, (r2, rmse, p) in MODELS.items()}
for k, v in iv.items():
    print(f"  {k}: sd in [{v[0]:.4f}, {v[1]:.4f}]")
for a, b in itertools.combinations(iv, 2):
    x = inter(iv[a], iv[b])
    print(f"  {a} & {b}: {'DISJOINT' if x is None else 'overlap [%.4f, %.4f]' % x}")
tri = inter(inter(iv["MLR"], iv["RF"]) or (1, 0), iv["ANN"])
print(f"  all three: {'EMPTY' if tri is None else tri}")
gap = iv["RF"][0] / iv["MLR"][1]
print(f"  size of the MLR/RF gap: RF_min/MLR_max = {gap:.4f}  "
      f"({100*(gap-1):.1f}% in sd, {100*(gap**2-1):.1f}% in SStot)")

print("\n=== 3. RF & ANN alone pin sd; what should MLR then report? ===")
ra = inter(iv["RF"], iv["ANN"])
print(f"  RF & ANN => sd in [{ra[0]:.4f}, {ra[1]:.4f}]")
for sd in ra:
    print(f"   at sd={sd:.4f}: R2=0.69 forces RMSE={sd*math.sqrt(0.31):.4f}; "
          f"RMSE=0.16 forces R2={1-(0.16/sd)**2:.4f}")

print("\n=== 4. escape A: different RMSE denominator d for MLR ===")
print("  need MLR sd_max >= RF sd_min = %.4f" % iv["RF"][0])
need = (iv["RF"][0] * math.sqrt(1 - 0.695) / 0.165) ** 2 * n
print(f"  smallest admissible d: {need:.2f}  (n = {n}) -> "
      f"{'IMPOSSIBLE, needs d>n' if need > n else 'possible'}")
for d, lab in [(20, "n-1"), (16, "n-p-1, p=5"), (15, "n-p-1 (p=5, +intercept)")]:
    v = sd_interval(0.69, 0.16, d=d)
    print(f"   d={d} ({lab}): MLR sd in [{v[0]:.4f},{v[1]:.4f}] -> "
          f"{'overlaps RF' if inter(v, iv['RF']) else 'still disjoint from RF'}")
print("  escape A': RF's RMSE on an adjusted denominator (sklearn never does this):")
for d in (17, 16):
    v = sd_interval(0.82, 0.14, d=d)
    print(f"   RF d={d}: sd in [{v[0]:.4f},{v[1]:.4f}] -> "
          f"{'overlaps MLR' if inter(v, iv['MLR']) else 'disjoint from MLR'}")

print("\n=== 5. escape B: MLR's 0.69 is the ADJUSTED R2 (Materials Studio reports both) ===")
# R2adj = 1 - (1-R2)(n-1)/(n-p-1)  =>  R2 = 1 - (1-R2adj)(n-p-1)/(n-1)
p = 5
for adj in (0.685, 0.695):
    raw = 1 - (1 - adj) * (n - p - 1) / (n - 1)
    print(f"  R2adj={adj} (p={p}) -> raw R2={raw:.5f}")
lo = (0.16 - H) / math.sqrt(1 - (1 - (1 - (0.685 - 0)) * (n - p - 1) / (n - 1)))
raws = [1 - (1 - a) * (n - p - 1) / (n - 1) for a in (0.685, 0.695)]
mlr_adj = ((0.155) / math.sqrt(1 - min(raws)), (0.165) / math.sqrt(1 - max(raws)))
mlr_adj = (min(mlr_adj), max(mlr_adj))
print(f"  MLR sd under the adjusted reading: [{mlr_adj[0]:.4f}, {mlr_adj[1]:.4f}]")
x = inter(mlr_adj, ra)
print(f"  vs RF&ANN [{ra[0]:.4f},{ra[1]:.4f}]: "
      f"{'RECONCILED, overlap [%.4f, %.4f]' % x if x else 'STILL DISJOINT'}")

print("\n=== 6. escape C: the paper's own Eq. (4), R2 = SSreg/SStot ===")
# For a non-OLS predictor SSreg and SSres are independent: build an explicit
# witness with 21 points where Eq.(4) R2 = 0.82 and RMSE = 0.14 while sd takes
# ANY prescribed value -> Eq.(4) imposes no constraint linking R2 to RMSE.
import numpy as np
rng = np.random.default_rng(0)
for target_sd in (0.2874, 0.3300, 0.50):
    # y: mean 0, population sd = target_sd
    y = rng.normal(size=n)
    y = (y - y.mean()) / y.std() * target_sd
    SStot = (y ** 2).sum()
    # choose pred = ybar + a*u + b*v with u,v orthonormal in the centred space:
    # u along y (controls SSreg), v orthogonal (adds pure error)
    u = y / np.linalg.norm(y)
    v = rng.normal(size=n); v = v - v.mean(); v = v - (v @ u) * u; v /= np.linalg.norm(v)
    SSreg = 0.82 * SStot
    SSres = n * 0.14 ** 2
    # pred - ybar = a*u + b*v ; SSreg = a^2+b^2 ; SSres = (a-|y|)^2 + b^2
    # => a = (|y|^2 + SSreg - SSres)/(2|y|)
    ny = np.linalg.norm(y)
    a = (ny ** 2 + SSreg - SSres) / (2 * ny)
    b2 = SSreg - a ** 2
    ok = b2 >= -1e-12
    if ok:
        b = math.sqrt(max(b2, 0.0))
        pred = a * u + b * v
        print(f"  sd={target_sd}: Eq4 R2={((pred)**2).sum()/SStot:.4f}, "
              f"RMSE={math.sqrt(((y-pred)**2).sum()/n):.4f}  <- witness exists")
    else:
        print(f"  sd={target_sd}: no witness (b^2={b2:.4g})")

print("\n=== 7. the abstract's MLR R2 = 0.83 (l.7) with the body's RMSE 0.16 ===")
v = sd_interval(0.83, 0.16)
print(f"  sd in [{v[0]:.4f}, {v[1]:.4f}]  vs RF&ANN [{ra[0]:.4f},{ra[1]:.4f}] -> "
      f"{'overlap' if inter(v, ra) else 'DISJOINT (%.1f%% in sd)' % (100*(v[0]/ra[1]-1))}")
print("  -> the abstract's value is further from RF&ANN than the body's, so the")
print("     adjusted-R2 reading (escape B) does not also explain the abstract gap:")
for adj in (0.685, 0.695):
    print(f"     R2adj={adj} -> raw {1-(1-adj)*15/20:.4f}, abstract says 0.83")
print("  p that would make adj=0.69 and raw=0.83 consistent: "
      f"{20 - (1-0.83)*20/(1-0.69):.2f} descriptors (paper uses 5)")
