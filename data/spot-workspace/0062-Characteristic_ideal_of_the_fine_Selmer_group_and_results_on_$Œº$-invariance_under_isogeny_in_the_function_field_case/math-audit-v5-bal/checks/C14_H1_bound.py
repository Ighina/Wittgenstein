# Lemma 2.12 as printed: |H^1(G,B)| <= |B|^d AND |H^1(G,B)| <= |B|^{d(d-1)/2}, G = Z_p^d, B finite p-primary.
# Z_p^d acts on finite B through a finite quotient (Z/p^m)^d; continuous H^1 = inflation-limit.
# Trivial action: H^1 = Hom_cont(Z_p^d, B). Count homs brute force via (Z/p^m)^d -> B for m large.
from itertools import product
from math import gcd
def homs_trivial(p,d,Bord,m):
    # B = Z/Bord, homs (Z/p^m)^d -> Z/Bord: image of each generator x with p^m x = 0
    per = sum(1 for x in range(Bord) if (p**m*x) % Bord == 0)
    return per**d
for p in [2,3,5]:
    for d in [1,2,3]:
        for k in [1,2]:
            B=p**k
            h=homs_trivial(p,d,B,k+3)
            b1=B**d; b2=B**(d*(d-1)//2)
            print(f"p={p} d={d} B=Z/{B} trivial: |H^1|={h}  |B|^d={b1} ok={h<=b1}  |B|^(d(d-1)/2)={b2} ok={h<=b2}")
# d=1 nontrivial action: gamma acts on Z/p^k by unit u = 1+p (finite p-power order); H^1 = B/(u-1)B
for p in [3,5]:
    for k in [1,2,3]:
        u=1+p; B=p**k
        img={((u-1)*b)%B for b in range(B)}
        h=B//len(img)
        print(f"p={p} d=1 B=Z/{B} gamma=x{u}: |H^1|=|B/(u-1)B|={h} > |B|^0=1 : {h>1}")
