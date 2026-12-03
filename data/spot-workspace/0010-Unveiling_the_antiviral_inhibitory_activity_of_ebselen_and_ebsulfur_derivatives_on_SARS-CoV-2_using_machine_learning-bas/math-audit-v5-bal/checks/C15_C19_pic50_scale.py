# C15/C19: on which scale can an RMSE of 0.35 (or 0.05) possibly live?
# Eq. (1) of the paper (l.27) defines pIC50 = 1 / IC50(M).
from math import log10
print("Eq.(1) reading  pIC50 = 1/IC50(M):")
for ic in (1e-7, 1e-6, 1e-5, 1e-4):
    print(f"  IC50 = {ic*1e6:8.3f} uM -> pIC50 = 1/IC50 = {1/ic:12.1f}")
print("  an RMSE of 0.35 on that scale is a relative accuracy of ~1e-7 "
      "(0.35 / 1e6); the Eq.(6) intercept is 2.897 and residuals are said to be < 1")
print()
print("Conventional reading  pIC50 = -log10(IC50(M)):")
for ic in (1e-7, 1e-6, 1e-5, 1e-4):
    print(f"  IC50 = {ic*1e6:8.3f} uM -> pIC50 = {-log10(ic):6.2f}")
print("  RMSE 0.05-0.56 and an intercept of 2.897 are only commensurate with THIS scale")
print()
print("=> the RMSE numbers of C06/C09-C11/C15 and 'within the range of the data set' (C19)")
print("   are incompatible with Eq.(1) as literally written; they presuppose -log10.")
