# Lambda-module X = Z_p[[T]]/(f), f = T^10 + 3 (distinguished, Eisenstein), p = 3.
# |X / omega_n X| = 3^{v_3(Res(f, omega_n))}; check e_n = lambda*n + nu with nu < 0.
from sympy import symbols, resultant, Poly, multiplicity
T = symbols('T'); p = 3
f = T**10 + 3
for n in range(0, 5):
    w = (1+T)**(p**n) - 1
    r = resultant(f, w, T)
    e = multiplicity(p, abs(int(r)))
    print(n, "e_n =", e, " e_n - 10n =", e - 10*n)
