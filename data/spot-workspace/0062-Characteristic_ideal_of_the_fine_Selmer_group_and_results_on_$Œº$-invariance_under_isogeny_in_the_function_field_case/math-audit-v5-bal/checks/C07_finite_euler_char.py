# For Gamma ~ Z_p acting on a FINITE module M via gamma, H^0 = ker(gamma-1), H^1 = coker(gamma-1),
# so chi(Gamma, M) = |ker|/|coker| = 1 always. Random check on (Z/p^k)^d with random invertible gamma.
import random, itertools
from sympy import Matrix
def size_ker(A, p, k, d):
    N = p**k; cnt = 0
    for v in itertools.product(range(N), repeat=d):
        if all(sum(A[i][j]*v[j] for j in range(d)) % N == 0 for i in range(d)): cnt += 1
    return cnt
random.seed(1)
for trial in range(30):
    p = random.choice([3,5]); k = random.choice([1,2]); d = random.choice([1,2])
    N = p**k
    while True:
        G = [[random.randrange(N) for _ in range(d)] for _ in range(d)]
        if Matrix(G).det() % p != 0: break
    A = [[(G[i][j] - (1 if i == j else 0)) % N for j in range(d)] for i in range(d)]
    ker = size_ker(A, p, k, d); coker = N**d // ker  # |im| = N^d/|ker|, |coker| = N^d/|im| = |ker|
    img = set()
    for v in itertools.product(range(N), repeat=d):
        img.add(tuple(sum(A[i][j]*v[j] for j in range(d)) % N for i in range(d)))
    coker = N**d // len(img)
    assert ker == coker, (G, ker, coker)
print("30 random finite Gamma-modules: chi(Gamma, M) = |H^0|/|H^1| = 1 in every case")
