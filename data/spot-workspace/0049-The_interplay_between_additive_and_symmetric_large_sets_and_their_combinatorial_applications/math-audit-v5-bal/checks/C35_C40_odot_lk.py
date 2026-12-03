from fractions import Fraction

def odot(l, k, a, b):
    assert (k * k - k) % l == 0
    return l * a * b + k * (a + b) + (k * k - k) // l

# 1. When does the multiplier l*n + k vanish (l != 0, 1; l | k-1)?
zero_cases = set()
for l in range(-12, 13):
    if l in (0, 1):
        continue
    for k in range(-40, 41):
        if (k - 1) % l:
            continue
        for n in range(-60, 61):
            if l * n + k == 0:
                zero_cases.add(l)
print("l values with some n: l*n+k == 0 :", sorted(zero_cases))

# 2. l = -1: n = k is absorbing, n (.) A = {k}
for k in range(-5, 6):
    assert all(odot(-1, k, k, y) == k for y in range(-500, 501))
    assert all(odot(-1, k, y, k) == k for y in range(-500, 501))
print("l=-1: k is absorbing for k in -5..5 (checked y in [-500,500])")
print("l=-1,k=0: 0 (.) Z-window =", sorted({odot(-1, 0, 0, y) for y in range(-1000, 1001)}))

# 3. C38 counterexample for l=2, k=3: D = U_j [a_j, a_j+j], a_j = 10^(j+2), A = Z \ D
l, k = 2, 3
assert all(odot(l, k, -1, y) == y for y in range(-1000, 1001)), "-1 is identity"
assert all(odot(l, k, 0, y) == 3 * y + 3 for y in range(-1000, 1001))
J = 9
blocks = [(10 ** (j + 2), 10 ** (j + 2) + j) for j in range(1, J + 1)]
def inD(x):
    return any(a <= x <= b for a, b in blocks)
bad = [y for a, b in blocks for y in range(a, b + 1) if inD(odot(l, k, 0, y))]
print("C38: y in D with 0(.)y in D (should be empty):", bad)
# y not in D => (-1)(.)y = y in A. So F={-1,0} witnesses A syndetic in (Z,(.)_{2,3}) on all y
# (for y outside blocks trivially; for y in D_j, 3y+3 in [3a_j+3, 3a_j+3j+3] < a_{j+1}).
print("C38: largest gap of A (block length) up to j=%d:" % J, max(b - a + 1 for a, b in blocks))

# 4. C39: l=-1, A={k} is (.)-PS: k^{-1}A = Z is thick; contains no AP {a, a+d}, d != 0.
print("C39: |A| = 1, so no non-degenerate 2-term AP; k^{-1}{k} = Z checked above")

# 5. |l|>=2 sanity: n (.) A = c + (ln+k) A
for l in (2, -2, 3, -3, 5):
    for k in range(-20, 21):
        if (k - 1) % l:
            continue
        for n in range(-10, 11):
            c = k * n + (k * k - k) // l
            for x in range(-10, 11):
                assert odot(l, k, n, x) == c + (l * n + k) * x
print("identity n(.)x = kn+(k^2-k)/l + (ln+k)x verified on samples")
