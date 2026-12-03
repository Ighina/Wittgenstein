# C08 / C09 - two checks that need no supplementary table.
#
# (A) Scale: Eq. (1) defines pIC50 = 1/IC50(M).  Can Eq. (6) ever produce such
#     a value for plausible descriptor magnitudes?
# (B) Are the three reported (R^2_train, RMSE_train) pairs mutually compatible?
#     All three models share the SAME 21 training compounds and the same
#     response, so the total sum of squares SStot they imply must agree.
from fractions import Fraction as F

print("=== (A) scale of Eq. (6) vs Eq. (1) ===")
# Eq. (1): pIC50 = 1/IC50(M).  Ebselen-type M^Pro inhibitors: IC50 in the
# nanomolar-to-micromolar range.
for ic50_uM in (0.01, 0.1, 1.0, 10.0, 100.0):
    ic50_M = ic50_uM * 1e-6
    print(f"  IC50 = {ic50_uM:7.2f} uM -> Eq.(1) pIC50 = 1/IC50(M) = "
          f"{1/ic50_M:11.3g}   (-log10 scale would give "
          f"{-__import__('math').log10(ic50_M):5.2f})")

# Eq. (6) coefficients, l. 116
coef = {"Molecular flexibility": -0.507, "Zagreb index": 0.036,
        "S_aaCH": -0.057, "S_dO": -0.015, "Shadow length LY": 0.336}
intercept = 2.897
# generous upper magnitudes for these descriptors on a <=40-heavy-atom molecule
gen = {"Molecular flexibility": 50, "Zagreb index": 400,
       "S_aaCH": 100, "S_dO": 100, "Shadow length LY": 30}
upper = intercept + sum(abs(c) * gen[k] for k, c in coef.items())
print(f"\n  Eq. (6) intercept = {intercept}")
print("  generous bound on |Eq. (6) output| with all descriptors at their "
      f"largest plausible magnitude: {upper:.1f}")
print(f"  smallest Eq. (1) value in the range above: {1/(100e-6):.3g}")
print(f"  ratio = {1/(100e-6)/upper:.3g}x even against that absurd bound, and")
print("  3-7 orders of magnitude against realistic descriptor values; an")
print("  Eq. (6) output of order 3-6 cannot be the Eq. (1) quantity.  An")
print("  intercept of")
print("  2.897 and 'residue values less than 1' (l. 112) are only consistent")
print("  with the conventional pIC50 = -log10(IC50(M)).  The faulty half of")
print("  this pair is Eq. (1); recorded under claim C01.")

print("\n=== (B) (R^2, RMSE) pairs on the shared 21-compound training set ===")
n = 21
rows = [("MLR", F("0.69"), F("0.16")),   # l. 114
        ("RF",  F("0.82"), F("0.14")),   # l. 122
        ("ANN", F("0.89"), F("0.10"))]   # l. 122


def sstot_interval(r2, rmse, n, half=F(1, 200)):
    """SStot implied by R^2 = 1 - SSres/SStot and RMSE = sqrt(SSres/n),
    allowing +-0.005 rounding on each printed literal."""
    ss_lo = n * (rmse - half) ** 2
    ss_hi = n * (rmse + half) ** 2
    one_minus_lo = 1 - (r2 + half)      # smallest 1-R^2
    one_minus_hi = 1 - (r2 - half)      # largest 1-R^2
    return (ss_lo / one_minus_hi, ss_hi / one_minus_lo)


iv = {}
for name, r2, rmse in rows:
    lo, hi = sstot_interval(r2, rmse, n)
    iv[name] = (lo, hi)
    print(f"  {name:4s} R^2={float(r2):.2f} RMSE={float(rmse):.2f} -> "
          f"SStot in [{float(lo):.3f}, {float(hi):.3f}], "
          f"implied SD(y_train) in "
          f"[{(float(lo)/n)**0.5:.3f}, {(float(hi)/n)**0.5:.3f}]")

print("\n  pairwise overlap of the implied SStot intervals:")
for a, b in (("MLR", "RF"), ("MLR", "ANN"), ("RF", "ANN")):
    lo = max(iv[a][0], iv[b][0])
    hi = min(iv[a][1], iv[b][1])
    print(f"    {a}-{b}: " + ("overlap [%.3f, %.3f]" % (float(lo), float(hi))
                              if lo <= hi else "DISJOINT"))
print("\n  NB this test assumes the STANDARD R^2 = 1 - SSres/SStot and")
print("  RMSE with denominator n.  Under the paper's own Eq. (4) (the")
print("  explained-variance ratio) R^2 does not determine SSres for a")
print("  non-OLS fit, so the MLR/RF tension below is a flag, not a proof.")
