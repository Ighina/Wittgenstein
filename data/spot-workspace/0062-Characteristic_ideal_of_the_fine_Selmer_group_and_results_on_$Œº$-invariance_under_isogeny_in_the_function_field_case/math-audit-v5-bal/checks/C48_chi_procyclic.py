# chi(Z_l, M)=#ker(gamma-1)/#coker(gamma-1)=1 for finite M (step used in C48/C49 HS bookkeeping)
import itertools, random
from sympy import Matrix
random.seed(1)
def count_ker_coker(Mt, n, mod):
    vecs = list(itertools.product(range(mod), repeat=n))
    img = set(); ker = 0
    for v in vecs:
        w = tuple(sum(Mt[i][j]*v[j] for j in range(n)) % mod for i in range(n))
        img.add(w); ker += all(x == 0 for x in w)
    return ker, mod**n // len(img)
bad = 0
for trial in range(200):
    mod = random.choice([2, 3, 4, 9]); n = random.choice([1, 2])
    while True:
        g = [[random.randrange(mod) for _ in range(n)] for _ in range(n)]
        if Matrix(g).det() % mod and __import__('math').gcd(int(Matrix(g).det()), mod) == 1: break
    T = [[g[i][j] - (i == j) for j in range(n)] for i in range(n)]
    k, c = count_ker_coker(T, n, mod)
    bad += (k != c)
print("trials=200, ker!=coker count:", bad)
