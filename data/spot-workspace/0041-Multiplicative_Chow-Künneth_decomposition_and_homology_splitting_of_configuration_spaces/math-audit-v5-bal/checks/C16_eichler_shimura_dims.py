# Check dim H^1(SL2(Z), Sym^l) = 2 s_{l+2} + 1 for l>0 even, 0 otherwise; H^0 = Q iff l = 0.
# SL2(Z) = Z/4 *_{Z/2} Z/6 (Mayer-Vietoris): h0 - h1 = d(Z4) + d(Z6) - d(Z2).
import cmath


def inv_dim(order, l):
    z = cmath.exp(2j * cmath.pi / order)
    tot = 0
    for k in range(order):
        tot += sum((z ** k) ** (l - 2 * j) for j in range(l + 1))
    return round((tot / order).real)


def cusp(k):
    if k % 2 or k < 12 or k == 14:
        return 0
    return k // 12 - 1 if k % 12 == 2 else k // 12


bad = []
for l in range(0, 80):
    h0 = 1 if l == 0 else 0
    chi = inv_dim(4, l) + inv_dim(6, l) - inv_dim(2, l)
    h1 = h0 - chi
    pred = (2 * cusp(l + 2) + 1) if (l > 0 and l % 2 == 0) else 0
    if h1 != pred:
        bad.append((l, h1, pred))
    if l < 14:
        print(l, "h0", h0, "h1", h1, "paper", pred)
print("mismatches:", bad)
