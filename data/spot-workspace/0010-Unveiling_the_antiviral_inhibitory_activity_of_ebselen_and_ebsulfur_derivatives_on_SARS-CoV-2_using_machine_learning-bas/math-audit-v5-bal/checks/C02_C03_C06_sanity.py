"""Attack passes for C02 (Eq. 2, |r| <= 1), C03 (Eq. 3, VIF >= 1),
C06 (Eq. 5, RMSE >= 0 and = 0 iff exact).  Looking for a counterexample.
"""
import itertools, math, random
import sympy as sp

# ---- C02: r = C(x,y)/sqrt(Vx*Vy), is |r| <= 1 ? -------------------------
def corr(x, y):
    n = len(x)
    mx = sum(x) / n
    my = sum(y) / n
    c = sum((a - mx) * (b - my) for a, b in zip(x, y)) / n
    vx = sum((a - mx) ** 2 for a in x) / n
    vy = sum((b - my) ** 2 for b in y) / n
    if vx == 0 or vy == 0:
        return None
    return c / math.sqrt(vx * vy)

worst = 0.0
bad = []
# exhaustive small integer grids
for n in (2, 3, 4):
    for x in itertools.product(range(-2, 3), repeat=n):
        for y in itertools.product(range(-2, 3), repeat=n):
            r = corr(x, y)
            if r is None:
                continue
            worst = max(worst, abs(r))
            if abs(r) > 1 + 1e-12:
                bad.append((x, y, r))
random.seed(0)
for _ in range(200000):
    n = random.randint(2, 8)
    x = [random.gauss(0, random.choice([1e-6, 1, 1e6])) for _ in range(n)]
    y = [random.gauss(0, random.choice([1e-6, 1, 1e6])) for _ in range(n)]
    r = corr(x, y)
    if r is not None and abs(r) > 1 + 1e-9:
        bad.append((x, y, r))
print(f"C02: exhaustive grids (n<=4, entries -2..2) + 200000 random samples")
print(f"     max |r| found = {worst!r};  violations of |r|<=1: {len(bad)}")

# symbolic proof for n = 3: 1 - r^2 is a sum of squares / positive denominator
x1, x2, x3, y1, y2, y3 = sp.symbols('x1 x2 x3 y1 y2 y3', real=True)
X = [x1, x2, x3]; Y = [y1, y2, y3]
mx = sum(X) / 3; my = sum(Y) / 3
cxy = sum((a - mx) * (b - my) for a, b in zip(X, Y)) / 3
vx = sum((a - mx) ** 2 for a in X) / 3
vy = sum((b - my) ** 2 for b in Y) / 3
disc = sp.simplify(sp.expand(vx * vy - cxy ** 2))
print(f"C02: n=3 symbolic Vx*Vy - C(x,y)^2 factored = {sp.factor(disc)}")
print(f"     (a sum of squares / 9 => |r| <= 1 holds, Cauchy-Schwarz)")

# ---- C03: VIF = 1/(1-R2) on 0 <= R2 < 1 --------------------------------
vals = [0, 0.1, 0.3, 0.49, 0.7, 0.9, 0.99, 0.999]
print("\nC03: R2 -> VIF")
print("     " + ", ".join(f"{v}->{1/(1-v):.4g}" for v in vals))
print(f"     VIF >= 1 on all: {all(1/(1-v) >= 1 - 1e-15 for v in vals)}; "
      f"VIF=1 iff R2=0: {abs(1/(1-0)-1) < 1e-15}")
print("     threshold VIF<10 <=> R2 < 0.9 ; VIF<5 <=> R2<0.8 (standard)")
R2 = sp.Symbol('R2')
print(f"     d/dR2 1/(1-R2) = {sp.simplify(sp.diff(1/(1-R2), R2))} > 0 on [0,1)")
# what if the Eq.(4) R2 (which C05 shows can exceed 1) were plugged in?
print(f"     Eq.(4) value 5 (see C04_C05 script) -> VIF = {1/(1-5)} (negative!)")

# ---- C06: RMSE ---------------------------------------------------------
def rmse(ye, yp):
    n = len(ye)
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(ye, yp)) / n)

neg = 0; zero_but_wrong = 0; exact_but_nonzero = 0
for n in (1, 2, 3):
    for ye in itertools.product(range(-2, 3), repeat=n):
        for yp in itertools.product(range(-2, 3), repeat=n):
            v = rmse(ye, yp)
            if v < 0:
                neg += 1
            if v == 0 and tuple(ye) != tuple(yp):
                zero_but_wrong += 1
            if tuple(ye) == tuple(yp) and v != 0:
                exact_but_nonzero += 1
print(f"\nC06: exhaustive n<=3 over -2..2: negative RMSE {neg}, "
      f"RMSE=0 with y_pred != y_exp {zero_but_wrong}, "
      f"exact fit with RMSE!=0 {exact_but_nonzero}")
print("     monotone in each |residual|: "
      f"{rmse([0,0],[1,0]) < rmse([0,0],[2,0])}")
