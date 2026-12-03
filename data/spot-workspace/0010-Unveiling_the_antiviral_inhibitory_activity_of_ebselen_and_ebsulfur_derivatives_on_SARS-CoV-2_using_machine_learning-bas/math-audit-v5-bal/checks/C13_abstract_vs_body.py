# C13 / C09 / C10 / C11 - the three models' reported statistics, as printed in
# the abstract (l. 7), in the body (ll. 112-114, 122, 140) and in the
# discussion (l. 160).  Pure arithmetic comparison of literals read off the
# manuscript; no data needed.
from fractions import Fraction as F

# abstract, l. 7
abstract = {
    "R2_train":  {"MLR": F("0.83"), "RF": F("0.82"), "ANN": F("0.92")},
    "RMSE_test": {"MLR": F("0.27"), "RF": F("0.18"), "ANN": F("0.09")},
}
# body: MLR l. 114, RF l. 122, ANN l. 122 (R2, RMSE train) and l. 140 (RMSE test)
body = {
    "R2_train":  {"MLR": F("0.69"), "RF": F("0.82"), "ANN": F("0.89")},
    "RMSE_test": {"MLR": F("0.56"), "RF": F("0.18"), "ANN": F("0.05")},
}
# discussion, l. 160 (ANN only)
discussion = {"R2_train": {"ANN": F("0.89")},
              "RMSE_test": {"ANN": F("0.05")}}

print(f"{'metric':10s} {'model':4s} {'abstract':>9s} {'body':>7s} "
      f"{'equal?':>7s} {'ratio':>7s}")
bad = []
for metric in abstract:
    for m in ("MLR", "RF", "ANN"):
        a, b = abstract[metric][m], body[metric][m]
        eq = (a == b)
        print(f"{metric:10s} {m:4s} {float(a):9.2f} {float(b):7.2f} "
              f"{str(eq):>7s} {float(a/b):7.3f}")
        if not eq:
            bad.append((metric, m, a, b))

print("\nmismatches:")
for metric, m, a, b in bad:
    # could rounding of one common underlying value explain it?
    print(f"  {m} {metric}: abstract {float(a)} vs body {float(b)}; "
          f"|diff| = {float(abs(a-b)):.2f}  "
          f"(> 0.005, so not a rounding of one value)")

print("\ndiscussion (l. 160) vs body for the ANN:")
for metric in discussion:
    a, b = discussion[metric]["ANN"], body[metric]["ANN"]
    print(f"  {metric}: discussion {float(a)} vs body {float(b)} -> {a == b}")
print("  -> the discussion repeats the BODY's numbers, not the abstract's,")
print("     so the abstract is the outlier, twice over, for MLR and ANN.")

print("\nmodel ordering, best (highest R2 / lowest test RMSE) first:")
for src, tab in (("abstract", abstract), ("body", body)):
    order_r2 = sorted(tab["R2_train"], key=lambda m: -tab["R2_train"][m])
    order_rm = sorted(tab["RMSE_test"], key=lambda m: tab["RMSE_test"][m])
    print(f"  {src:8s} by R2: {order_r2}   by test RMSE: {order_rm}")

print("\nthe paper's own stated acceptance criterion, R2 > 0.6 (l. 65):")
for src, tab in (("abstract", abstract), ("body", body)):
    for m in ("MLR", "RF", "ANN"):
        v = tab["R2_train"][m]
        print(f"  {src:8s} {m:4s} R2 = {float(v):.2f} > 0.6 -> {v > F('0.6')}")

print("\nMLR generalisation gap, body numbers "
      "(RMSE train l. 114 = 0.16, RMSE test l. 114 = 0.56):")
print(f"  ratio test/train = {float(F('0.56')/F('0.16')):.2f}")
print("RF: ", float(F("0.18") / F("0.14")))
print("ANN (RMSE test 0.05 < RMSE train 0.10): ratio =",
      float(F("0.05") / F("0.10")))

print("\nANN 4-(5-5-5)-1 free-parameter count vs 21 training compounds:")
layers = [4, 5, 5, 5, 1]
w = sum(layers[i] * layers[i + 1] for i in range(len(layers) - 1))
b = sum(layers[1:])
print(f"  weights {w} + biases {b} = {w + b} parameters, "
      f"n_train = 21 -> {(w + b) / 21:.2f} parameters per training point")
print("  (3 hidden layers of 5 neurons: both inside Table 1(b)'s grid"
      " {1,2,3} x {2,...,8})")
