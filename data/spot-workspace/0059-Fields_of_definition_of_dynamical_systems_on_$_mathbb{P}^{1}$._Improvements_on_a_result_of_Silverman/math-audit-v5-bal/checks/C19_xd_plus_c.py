# C19: "If xi contains a polynomial, either xi contains x^d or there is a unique K-point with
# ramification index d."  Test f = x^3 + 1 (d = 3).
import sympy as sp
x, u = sp.symbols('x u')
for d, c in [(3, 1), (5, 2), (3, sp.I)]:
    f = x**d + c
    crit = sp.roots(sp.Poly(sp.diff(f, x), x))           # finite critical points with multiplicity
    ram = {p: m + 1 for p, m in crit.items()}
    ram['oo'] = d                                         # polynomial: infinity totally ramified
    tot = [p for p, e in ram.items() if e == d]
    print(f"f = {f}: ramification indices {ram}; points with e = d: {tot}")
# f = x^3+1 is not conjugate to x^3: compare fixed-point multiplier multisets
def mults(f):
    fp = sp.Poly(sp.numer(sp.together(f - x)), x)
    ms = [sp.N(sp.diff(f, x).subs(x, r)) for r in sp.roots(fp, multiple=True)]
    return sorted([complex(m) for m in ms], key=lambda z: (round(z.real, 6), round(z.imag, 6)))
print("x^3   finite fixed multipliers:", mults(x**3), "+ infinity (multiplier 0)")
print("x^3+1 finite fixed multipliers:", [complex(round(m.real,6),round(m.imag,6)) for m in mults(x**3+1)], "+ infinity (multiplier 0)")
print("x^3 has two superattracting fixed points (0, inf); x^3+1 has one -> not PGL2-conjugate")
