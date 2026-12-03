# Gamma = Z_p (cd 1). HS degenerates: 0 -> H^1(G,H^{n-1}) -> H^n(K) -> H^0(G,H^n) -> 0.
# h0[b]=#H^0(G,H^b), h1[b]=#H^1(G,H^b), H^b=0 for b>=3. Check chi_fl == chi(H^2)chi(H^0)/chi(H^1).
import random
from fractions import Fraction as F
random.seed(1)
for trial in range(2000):
    h0=[random.randint(1,50) for _ in range(3)]+[1,1]; h1=[random.randint(1,50) for _ in range(3)]+[1,1]
    HK=[h0[n]*(h1[n-1] if n>=1 else 1) for n in range(5)]
    chifl=F(1)
    for n in range(5): chifl*=F(HK[n])**((-1)**n)
    chi=[F(h0[b],h1[b]) for b in range(3)]
    assert chifl==chi[2]*chi[0]/chi[1], (h0,h1)
print("2000 random instances: chi_fl == chi(G,H2)*chi(G,H0)/chi(G,H1)  OK")
