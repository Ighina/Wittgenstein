# Exact check on X = P^1 (d = 1), where CH = H and Kunneth holds integrally.
# CH(P^1) basis e0 = [X] (=1), e1 = h = [pt].  CH(P^1 x P^1) basis u (x) v.
# Paper's projectors (l.28): pi0 = [X] x o, pi2 = o x [X], pi1 = Delta - pi0 - pi2.
# Two action conventions for a correspondence alpha in CH(X x X):
#   std : alpha_*(z) = p2_*(alpha . p1^* z)
#   tr  : alpha_*(z) = p1_*(alpha . p2^* z)
import itertools, numpy as np
deg = lambda i, j: 1 if i + j == 1 else 0          # deg(e_i . e_j)
def corr_matrix(alpha, conv):
    M = np.zeros((2, 2), dtype=int)                 # M[out, in]
    for (u, v), c in alpha.items():
        for z in range(2):
            if conv == 'std': M[v, z] += c * deg(u, z)
            else:             M[u, z] += c * deg(v, z)
    return M
Delta = {(1, 0): 1, (0, 1): 1}                      # [Delta] = pt x X + X x pt on P^1
pi = {0: {(0, 1): 1}, 2: {(1, 0): 1}}
pi[1] = {k: Delta.get(k, 0) - pi[0].get(k, 0) - pi[2].get(k, 0) for k in Delta}
# Delta_3 in CH_1((P^1)^3): h1h2 + h1h3 + h2h3, as a vector on basis e_a(x)e_b(x)e_c
D3 = np.zeros(8, dtype=int)
for a, b, c in itertools.product(range(2), repeat=3):
    if a + b + c == 2: D3[4*a + 2*b + c] = 1
def name(v):
    lab = {0: 'X', 1: 'o'}
    return ' + '.join(f"{v[4*a+2*b+c]}*{lab[a]}x{lab[b]}x{lab[c]}"
                      for a, b, c in itertools.product(range(2), repeat=3) if v[4*a+2*b+c]) or '0'
for conv in ('std', 'tr'):
    P = {k: corr_matrix(pi[k], conv) for k in pi}
    act = lambda i, j, k: np.kron(np.kron(P[i], P[j]), P[k]) @ D3
    print(f"--- convention {conv}: pi0 acts as\n{P[0]}")
    for s in (2, 4):
        tot = sum(act(i, j, k) for i, j, k in itertools.product(range(3), repeat=3) if i + j + k == s)
        print(f"  sum_(i+j+k={s}) (pi_i x pi_j x pi_k)_*[D3] = {name(tot)};  equals [D3]? {np.array_equal(tot, D3)}")
    print(f"  (pi0 x pi2 x pi2)_*[D3] = {name(act(0,2,2))};  equals [X]x o x o? {name(act(0,2,2)) == '1*Xxoxo'}")
print(f"[D3] = {name(D3)}")
# (1): D3 = D2 x o + perm - X x o x o - perm.  On P^1: D2 x o = (oxX + Xxo) x o
rhs = np.zeros(8, dtype=int)
for pos in range(3):           # Delta_(2) on the two factors other than pos, o at pos
    for a, b, c in itertools.product(range(2), repeat=3):
        idx = (a, b, c)
        if idx[pos] == 1 and sum(idx) == 2: rhs[4*a+2*b+c] += 1
for pos in range(3):           # X at pos, o elsewhere
    idx = [1, 1, 1]; idx[pos] = 0; rhs[4*idx[0]+2*idx[1]+idx[2]] -= 1
print("eq (1) RHS =", name(rhs), " equals [D3]?", np.array_equal(rhs, D3))
