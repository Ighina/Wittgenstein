from fractions import Fraction as F
g = F(500)*7*10**9*365
print("C15 annual breath CO2 (Pg):", float(g/10**15))
pg = g/10**15
print("C16 fraction of 760:", float(pg/760*100), "%")
for k in (F(78,10), F(781,100)):
    print(" ppmv at", float(k), "Pg/ppmv:", float(pg/k))
print(" Pg implied by 0.1268 ppmv at 7.8:", float(F(1268,10000)*F(78,10)))
s = F(104,70)
for base in (F(1638,10000), F(1268,10000)):
    print("C17 base", float(base), "-> 2086 resting", round(float(base*s),4),
          "; active factor 0.25/base =", round(float(F(25,100)/base),3),
          "; 2086 active (0.25 scaled) =", round(float(F(25,100)*s),4))
print("factor implied by 0.5/0.2434 =", round(0.5/float(F(1638,10000)*s),3))
