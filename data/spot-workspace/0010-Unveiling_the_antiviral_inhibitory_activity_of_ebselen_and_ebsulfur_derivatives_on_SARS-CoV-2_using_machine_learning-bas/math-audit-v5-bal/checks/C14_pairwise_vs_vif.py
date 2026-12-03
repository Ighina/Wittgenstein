# C14 - "pairwise descriptor correlations < 0.7 ... VIF < 10 ... therefore the
# five descriptors were not multicollinear" (l. 118).
#
# (1) Is the pairwise half of the argument sufficient on its own?  Counterexample.
# (2) What does the paper's own Eq. (3), read with the only R^2 it defines
#     (Eq. (4), the model R^2 = 0.69 for MLR), give for VIF?
import numpy as np

rng = np.random.default_rng(1)
n = 21                                  # the paper's training-set size
# four centred, mutually ORTHOGONAL, equal-norm descriptors ...
A = rng.normal(size=(n, 4))
A = A - A.mean(axis=0)
Q, _ = np.linalg.qr(A)                  # orthonormal columns, still centred
x = Q
x5 = x.sum(axis=1)                      # ... and a fifth that is their sum
X = np.column_stack([x, x5])

C = np.corrcoef(X, rowvar=False)
off = [abs(C[i, j]) for i in range(5) for j in range(i + 1, 5)]
print("5 descriptors, x5 = x1+x2+x3+x4 exactly")
print("pairwise |r| values:", np.round(sorted(off), 3))
print("max pairwise |r| =", round(max(off), 4), " < 0.7 ->", max(off) < 0.7)

print("\nauxiliary-regression VIF of each descriptor:")
Xc = X - X.mean(axis=0)
for j in range(5):
    others = np.delete(Xc, j, axis=1)
    beta, *_ = np.linalg.lstsq(others, Xc[:, j], rcond=None)
    resid = Xc[:, j] - others @ beta
    sstot = float((Xc[:, j] ** 2).sum())
    r2 = 1 - float((resid ** 2).sum()) / sstot
    vif = np.inf if r2 >= 1 - 1e-12 else 1 / (1 - r2)
    print(f"  descriptor {j+1}: R^2_aux = {r2:.12f}  VIF = {vif:.3g}")

print("\n-> all pairwise |r| below 0.7 (max 0.5) while the design matrix is")
print("   exactly singular: 'pairwise r < 0.7' alone does NOT exclude")
print("   multicollinearity.  The paper's conclusion survives only because")
print("   it also invokes VIF < 10, which this counterexample violates")
print("   (VIF = inf), i.e. the VIF clause is doing all the work.")

print("\nEq. (3) read literally with the paper's only defined R^2 (Eq. (4)):")
for r2, name in ((0.69, "MLR training R^2, l. 114"),
                 (0.82, "RF  training R^2, l. 122"),
                 (0.89, "ANN training R^2, l. 122")):
    print(f"  VIF = 1/(1-{r2}) = {1/(1-r2):.3f}   [{name}]")
print("  -> one number per MODEL, not 'the VIF values for each descriptor'")
print("     (l. 118).  The per-descriptor VIFs the paper reports can only come")
print("     from the descriptor-on-other-descriptors auxiliary regression,")
print("     which the paper never states (gap recorded under claim C03).")
