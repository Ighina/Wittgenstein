# Checks for claims C01-C08 (Section 2.2 symmetric operation)
import itertools, sympy as sp
from fractions import Fraction as Fr

def e_std(xs, j):
    return sum(sp.Mul(*c) for c in itertools.combinations(xs, j))
def e_literal_le(xs, j):  # sum over 1<=i1<=...<=ij<=n (complete homogeneous)
    return sum(sp.Mul(*c) for c in itertools.combinations_with_replacement(xs, j))
def all_nonempty(xs):
    return sum(sp.Mul(*c) for r in range(1, len(xs)+1) for c in itertools.combinations(xs, r))

print("== C01 ==")
for n in (1, 2, 3):
    X = sp.symbols(f"X1:{n+1}")
    for j in range(1, n+1):
        a, b, s = sp.expand(e_literal_le(X, j)), sp.expand(all_nonempty(X)), sp.expand(e_std(X, j))
        print(n, j, "le-form==subset-form:", sp.expand(a-b) == 0, "| le==std:", sp.expand(a-s) == 0,
              "| subset==std:", sp.expand(b-s) == 0)
X = sp.symbols("X1:3")
print("n=2,j=1 le-form:", sp.expand(e_literal_le(X, 1)), " subset-form:", sp.expand(all_nonempty(X)))
print("n=2,j=2 le-form:", sp.expand(e_literal_le(X, 2)))

print("== C02, C03, C05 (standard e_j) ==")
l, k = sp.symbols("l k")
for n in range(1, 6):
    A = sp.symbols(f"a1:{n+1}")
    P = sp.Mul(*[(ai + 1) for ai in A])
    ok2 = sp.expand(P - (sum(e_std(A, j) for j in range(1, n+1)) + 1)) == 0
    c = sum(l**(j-1)*k**(n-j)*e_std(A, j) for j in range(1, n+1)) + (k**n - k)/l
    ok3 = sp.simplify(sp.Mul(*[(l*ai + k) for ai in A]) - (l*c + k)) == 0
    G2 = sum(l**(len(G)-1)*k**(n-len(G))*sp.Mul(*G) for r in range(1, n+1)
             for G in itertools.combinations(A, r)) + (k**n - k)/l
    ok5 = sp.simplify(c - G2) == 0
    # C02 under the literal (<=) definition
    ok2lit = sp.expand(P - (sum(e_literal_le(A, j) for j in range(1, n+1)) + 1)) == 0
    print(n, "C02:", ok2, "C03:", ok3, "C05:", ok5, "| C02 with literal <= e_j:", ok2lit)

print("== C04: c in Z iff l | k(k-1)  (c integer for integer a iff l | k^n - k) ==")
bad = []
for n in range(1, 5):
    for kk in range(1, 8):
        for ll in range(1, 8):
            lhs = (kk**n - kk) % ll == 0   # c in Z (for all / any integer a)
            rhs = (kk*(kk-1)) % ll == 0
            if lhs != rhs: bad.append((n, kk, ll, kk**n-kk, kk*(kk-1)))
print("mismatches (n,k,l,k^n-k,k(k-1)) first 8:", bad[:8], "total", len(bad))
print("mismatches with n=2:", [b for b in bad if b[0] == 2])
# explicit witness n=3,k=2,l=3,a=(0,0,0)
n, kk, ll = 3, 2, 3
prod = kk**3
c = Fr(prod - kk, ll)
print("witness n=3,k=2,l=3,a=0: prod(l a_j+k)=", prod, " c=", c, " k(k-1)=", kk*(kk-1), "3|2?", 2 % 3 == 0)

print("== C06, C07 ==")
a, b = sp.symbols("a b")
lhs = ((l*a + k)*(l*b + k) - k)/l
print("C06 identity:", sp.simplify(lhs - (l*a*b + k*(a+b) + (k**2-k)/l)) == 0)
bad7 = [(ll, kk) for ll in range(-6, 7) if ll for kk in range(-6, 7)
        for aa in range(-3, 4) for bb in range(-3, 4)
        if (((ll*aa+kk)*(ll*bb+kk) - kk) % ll == 0) != ((kk*kk-kk) % ll == 0)]
print("C07 mismatches:", bad7[:5])

print("== C08: is (Z, odot_{l,k}) a group? ==")
def odot(ll, kk, x, y): return ll*x*y + kk*(x+y) + (kk*kk-kk)//ll
for ll, kk in [(1, 0), (1, 1), (1, -3), (2, 1), (2, 3), (3, 1)]:
    assert (kk*kk-kk) % ll == 0
    R = range(-50, 51)
    ids = [e for e in R if all(odot(ll, kk, e, x) == x for x in range(-10, 11))]
    if not ids:
        print((ll, kk), "no identity in [-50,50]; identity would be (1-k)/l =", Fr(1-kk, ll)); continue
    e = ids[0]
    noinv = [x for x in range(-5, 6) if not any(odot(ll, kk, x, y) == e for y in range(-200, 201))]
    print((ll, kk), "identity", e, "elements in [-5,5] with no inverse in [-200,200]:", noinv)
print("l=1,k=0 is ordinary multiplication: 2*y=1 has no integer solution")
