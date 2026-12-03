"""C01 -- Eq. (1):  pIC50 = 1 / IC50(M).

Internal-consistency test against the scale on which the paper actually uses
pIC50:
  * Eq. (6) (l. 116) predicts pIC50 with intercept 2.897 and five descriptor
    terms of order 1-4, so its output is a small number (order 1-10);
  * the paper says the Eq.-(6) residuals are "less than 1" (l. 112) and reports
    RMSE values 0.09-0.56 on that same variable (ll. 112-114, 122, abstract).

So the response variable must have values of order 1-10 and spread of order 1.
Compare what Eq. (1) gives, and what the conventional pIC50 = -log10(IC50/M)
gives, over the IC50 range relevant to M^Pro inhibitors (the assays in this
paper run at <= 100 uM, l. 79; the positive control PF-07321332 at 100 nM,
l. 98).
"""
import math

print(f"{'IC50':>10} | {'Eq.(1) 1/IC50(M)':>20} | {'-log10(IC50/M)':>16}")
for label, ic50_M in [("1 nM", 1e-9), ("10 nM", 1e-8), ("100 nM", 1e-7),
                      ("1 uM", 1e-6), ("10 uM", 1e-5), ("100 uM", 1e-4),
                      ("1 mM", 1e-3)]:
    print(f"{label:>10} | {1.0/ic50_M:20.4g} | {-math.log10(ic50_M):16.2f}")

print()
# What IC50 would Eq. (1) need in order to land on the scale of Eq. (6)?
for target in (2.897, 5.0, 10.0):
    print(f"Eq.(1) returns {target:6.3f}  <=>  IC50 = {1.0/target:.4g} M "
          f"= {1.0/target*1e3:.4g} mM")

print()
# Eq. (6) evaluated with plausible descriptor magnitudes for these molecules
# (molecular flexibility ~0-2, Zagreb index ~60-120, S_aaCH ~5-20,
#  S_dO ~5-20, shadow length LY ~5-12 A)
def eq6(flex, zagreb, s_aaCH, s_dO, LY):
    return (-0.507 * flex + 0.036 * zagreb - 0.057 * s_aaCH
            - 0.015 * s_dO + 0.336 * LY + 2.897)

lo = eq6(2.0, 60, 20, 20, 5.0)
hi = eq6(0.0, 120, 5, 5, 12.0)
print(f"Eq.(6) output over plausible descriptor ranges: {lo:.3f} .. {hi:.3f}")
print("Eq.(1) output over the whole nM-mM IC50 range:  1e3 .. 1e9")
print("=> the two scales are disjoint by five to nine orders of magnitude;")
print("   -log10(IC50/M) (3..9) is the only scale compatible with Eq. (6).")
