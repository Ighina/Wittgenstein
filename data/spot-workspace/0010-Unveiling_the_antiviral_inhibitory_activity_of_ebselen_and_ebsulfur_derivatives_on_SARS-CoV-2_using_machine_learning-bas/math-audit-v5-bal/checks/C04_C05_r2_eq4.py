"""C04 / C05 -- Eq. (4) of the paper:

      R2_paper = sum_i (y_pred_i - ybar)^2 / sum_i (y_exp_i - ybar)^2 ,  ybar = mean(y_exp)

C04 audited claim: R2_paper equals the coefficient of determination
      R2_std = 1 - sum (y_exp - y_pred)^2 / sum (y_exp - ybar)^2
for arbitrary prediction vectors.
C05 audited claim: R2_paper lies in [0,1].

Exact rational arithmetic (fractions.Fraction) -- no floating point.
"""
from fractions import Fraction as F

def mean(v):
    return sum(v, F(0)) / len(v)

def r2_paper(yexp, ypred):
    yb = mean(yexp)
    return sum((p - yb) ** 2 for p in ypred) / sum((e - yb) ** 2 for e in yexp)

def r2_std(yexp, ypred):
    yb = mean(yexp)
    return 1 - (sum((e - p) ** 2 for e, p in zip(yexp, ypred))
                / sum((e - yb) ** 2 for e in yexp))

def rmse(yexp, ypred):
    return (sum((e - p) ** 2 for e, p in zip(yexp, ypred)) / len(yexp)) ** 0.5

cases = [
    ("A. n=2, predictions = data mirrored about ybar (perfect ANTI-correlation)",
     [F(0), F(1)], [F(1), F(0)]),
    ("B. n=2, over-dispersed predictions -> Eq.(4) > 1",
     [F(0), F(1)], [F(0), F(2)]),
    ("C. n=3, constant bias shift y_pred = y_exp + 10",
     [F(0), F(1), F(2)], [F(10), F(11), F(12)]),
    ("D. n=3, y_pred = ybar for every i (useless model)",
     [F(0), F(1), F(2)], [F(1), F(1), F(1)]),
    ("E. n=3, exact predictions y_pred = y_exp (sanity: both = 1)",
     [F(0), F(1), F(2)], [F(0), F(1), F(2)]),
    ("F. n=4, in-sample OLS fit of y on x (the only regime where they agree)",
     None, None),
]

# Case F: genuine OLS fit, x = 1..4, y = 1,3,2,5
x = [F(1), F(2), F(3), F(4)]
yF = [F(1), F(3), F(2), F(5)]
xb, yb = mean(x), mean(yF)
b = sum((xi - xb) * (yi - yb) for xi, yi in zip(x, yF)) / sum((xi - xb) ** 2 for xi in x)
a = yb - b * xb
cases[-1] = ("F. n=4, in-sample OLS fit of y on x (the only regime where they agree)",
             yF, [a + b * xi for xi in x])

print("case | Eq.(4) value | coeff. of determination | RMSE | agree? | in [0,1]?")
for name, ye, yp in cases:
    v4, vs = r2_paper(ye, yp), r2_std(ye, yp)
    print(f"{name}")
    print(f"   y_exp={[str(t) for t in ye]}  y_pred={[str(t) for t in yp]}")
    print(f"   Eq.(4) = {v4} = {float(v4):.6f}   R2_std = {vs} = {float(vs):.6f}"
          f"   RMSE = {rmse(ye,yp):.4f}")
    print(f"   agree = {v4 == vs}    Eq.(4) in [0,1] = {F(0) <= v4 <= F(1)}")
    print()
