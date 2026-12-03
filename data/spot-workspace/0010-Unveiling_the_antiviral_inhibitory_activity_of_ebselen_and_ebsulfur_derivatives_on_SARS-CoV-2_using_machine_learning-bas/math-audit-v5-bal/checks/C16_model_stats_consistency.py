# C16 / C15: are the reported model statistics mutually consistent?
# Abstract (l. 7):  R2(train) MLR 0.83, RF 0.82, ANN 0.92 ; RMSE(test) 0.27, 0.18, 0.09
# Body     : MLR R2 0.69 RMSE_tr 0.16 RMSE_te 0.56 (l.112-114)
#            RF  R2 0.82 RMSE_tr 0.14 RMSE_te 0.18 (l.122)
#            ANN R2 0.89 RMSE_tr 0.10 RMSE_te 0.05 (l.128+134)
# Discussion (l.160): ANN highest R2 = 0.89, lowest test RMSE = 0.05
from math import sqrt

abstract = {"MLR": (0.83, 0.27), "RF": (0.82, 0.18), "ANN": (0.92, 0.09)}
body     = {"MLR": (0.69, 0.56), "RF": (0.82, 0.18), "ANN": (0.89, 0.05)}

print("=== abstract vs body, same quantities ===")
for m in ("MLR", "RF", "ANN"):
    a, b = abstract[m], body[m]
    print(f"{m}: R2(train) abstract={a[0]} body={b[0]}  diff={round(a[0]-b[0],3)} | "
          f"RMSE(test) abstract={a[1]} body={b[1]}  diff={round(a[1]-b[1],3)}  "
          f"ratio={round(a[1]/b[1],2)}")

print()
print("=== ordering claim of l.160 against the body's own numbers ===")
r2 = {m: body[m][0] for m in body}
rm = {m: body[m][1] for m in body}
print(" argmax R2 =", max(r2, key=r2.get), "value", max(r2.values()))
print(" argmin RMSE(test) =", min(rm, key=rm.get), "value", min(rm.values()))
print(" l.160 ordering claim correct w.r.t. body numbers:",
      max(r2, key=r2.get) == "ANN" and min(rm, key=rm.get) == "ANN")
print("=== same ordering claim against the abstract's numbers ===")
r2a = {m: abstract[m][0] for m in abstract}
rma = {m: abstract[m][1] for m in abstract}
print(" argmax R2 =", max(r2a, key=r2a.get), "=", max(r2a.values()),
      "(l.160 says 0.89)   argmin RMSE =", min(rma, key=rma.get), "=", min(rma.values()),
      "(l.160 says 0.05)")

print()
print("=== implied training-set SD of pIC50, standard R2 = 1 - SSE/SST ===")
print("    (same 21 training points for all three models => SD must agree)")
def sd_interval(r2v, rmse, half=0.005):
    lo = (rmse - half) / sqrt(1 - (r2v - half))
    hi = (rmse + half) / sqrt(1 - (r2v + half))
    return (round(min(lo, hi), 4), round(max(lo, hi), 4))
iv = {}
for m in ("MLR", "RF", "ANN"):
    r2v = body[m][0]
    rmse_tr = {"MLR": 0.16, "RF": 0.14, "ANN": 0.10}[m]
    iv[m] = sd_interval(r2v, rmse_tr)
    print(f" {m}: R2={r2v} RMSE_train={rmse_tr} -> SD_y in {iv[m]}")
def disjoint(a, b):
    return a[1] < b[0] or b[1] < a[0]
print(" MLR vs RF intervals disjoint:", disjoint(iv["MLR"], iv["RF"]))
print(" MLR vs ANN intervals disjoint:", disjoint(iv["MLR"], iv["ANN"]))
print(" RF  vs ANN intervals disjoint:", disjoint(iv["RF"], iv["ANN"]))

print()
print("=== C15: external RMSE 0.35 placed against the paper's own RMSEs ===")
ext = 0.35
print(" 0.35 / ANN test RMSE (body 0.05)      =", round(ext/0.05, 1), "x")
print(" 0.35 / ANN test RMSE (abstract 0.09)  =", round(ext/0.09, 1), "x")
print(" 0.35 vs MLR test RMSE abstract 0.27   -> external ANN error is",
      "LARGER" if ext > 0.27 else "smaller", "than the rejected MLR model's test RMSE")
print(" 0.35 vs MLR test RMSE body 0.56       -> external ANN error is",
      "LARGER" if ext > 0.56 else "smaller")
