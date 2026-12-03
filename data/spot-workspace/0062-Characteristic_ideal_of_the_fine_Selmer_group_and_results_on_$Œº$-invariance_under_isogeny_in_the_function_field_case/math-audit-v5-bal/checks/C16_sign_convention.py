# Cor 2.17 with Def 2.16 (cohomology H^i(G, M) of the compact module M) for G = Gamma ~ Z_p, M = Lambda/p = F_p[[T]].
# gamma acts as multiplication by 1+T, so gamma-1 = multiplication by T on F_p[[T]].
# H^0 = ker(T) = 0 (F_p[[T]] is a domain); H^1 = coker(T) = F_p[[T]]/T = F_p.
# Model: a power series is determined by its coefficients; T shifts them. Check on a window of length N that
# T is injective on series (lowest nonzero coefficient moves up by one) and that the image is exactly {a_0 = 0}.
p, N = 3, 6
import itertools
ker = 0
for coeffs in itertools.product(range(p), repeat=N):
    shifted = (0,) + coeffs  # T * f, first N+1 coefficients
    if all(c == 0 for c in shifted):
        ker += 1
print("|ker T| on series with N coefficients (only 0 maps to 0):", ker)
print("image of T = {a_0 = 0}, so |coker T| = p =", p)
print("chi(Gamma, M) = |H^0|/|H^1| = 1/p -> ord_p = -1, while mu(Lambda/p) = 1 (Def 2.14)")
print("With homology (Howson) or with M^dual: H_0 = M_Gamma = F_p, H_1 = M^Gamma = 0 -> chi = p, ord_p = +1 = mu")
