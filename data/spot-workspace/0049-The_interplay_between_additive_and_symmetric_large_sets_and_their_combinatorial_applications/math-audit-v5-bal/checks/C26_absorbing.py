# C26/C54: in (Z, odot_t) the element t is absorbing, so {t} is odot_t-syndetic (F={t}), hence PS,
# and contains no non-degenerate A.P. (t=0 gives the multiplicative case C54).
import itertools
def odot(t,a,b): return a*b - t*(a+b) + t*t + t
R = range(-30,31)
for t in range(-6,7):
    assert all(odot(t,t,b)==t and odot(t,b,t)==t for b in R)
    # syndetic: S = U_{x in F} x^{-1}A with F={t}, A={t}: x^{-1}A = {y : t odot y in A} = Z
    assert all(odot(t,t,y) in {t} for y in R)
    # PS <=> t in A: thick T must contain t (take G={t}); check direction on random small A
print("t absorbing for odot_t, {t} syndetic in (Z,odot_t), t in -6..6: OK")
print("{t} contains a,a+d with d!=0? ", any(a in {t} and a+d in {t} for a in R for d in R if d))
# K(betaZ,odot_t) = {delta_t}: a two-sided ideal {delta_t} since t absorbing -> smallest ideal
