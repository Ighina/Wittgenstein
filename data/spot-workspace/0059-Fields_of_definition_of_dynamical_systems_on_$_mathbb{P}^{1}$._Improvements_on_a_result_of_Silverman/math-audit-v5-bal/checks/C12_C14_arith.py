# C12: zeta primitive n-th root, zeta^a = zeta  =>  a = 1 mod n.  C14: n != 1, a = 1 mod n, 2a + n d1 - n d2 = 0 => n = 2, a = d2 - d1.
import cmath
bad12 = [(n, a) for n in range(1, 30) for a in range(-60, 61)
         if abs(cmath.exp(2j*cmath.pi*a/n) - cmath.exp(2j*cmath.pi/n)) < 1e-9 and (a - 1) % n != 0]
print("C12 violations:", bad12)
bad14 = []; hits = set()
for n in range(0, 40):
    if n == 1: continue
    for a in range(-80, 81):
        if n == 0 and a != 1: continue          # a = 1 mod 0 means a = 1
        if n != 0 and (a - 1) % n: continue
        for d1 in range(0, 15):
            for d2 in range(0, 15):
                if 2*a + n*d1 - n*d2 == 0:
                    hits.add(n)
                    if not (n == 2 and a == d2 - d1): bad14.append((n, a, d1, d2))
print("C14 n values reached:", sorted(hits), " violations:", bad14[:5])
