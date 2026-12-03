# Lemma 2.3 sanity in discrete Boolean groups Z_2^m (every subset open):
# enumerate all U with 0 in U satisfying (1); check every maximal one has L+U = G,
# i.e. F_L = G \ (L+U) has empty interior (= is empty, discrete case).
# Also replay the C12-C14 construction on a non-maximal U with F_L nonempty.
import itertools
def run(m, d):
    G = list(range(2**m)); L = list(range(2**d))  # span of first d basis vectors
    good = []
    others = [g for g in G if g != 0]
    for r in range(len(others)+1):
        for S in itertools.combinations(others, r):
            U = frozenset((0,)+S)
            if all(not ({x^u for u in U} & {y^u for u in U}) for x in L for y in L if x != y):
                good.append(U)
    gs = set(good)
    maxl = [U for U in good if not any(U < W for W in gs)]
    bad = [U for U in maxl if {x^u for x in L for u in U} != set(G)]
    # construction check on every good U with F nonempty
    cons_fail = 0
    for U in good:
        F = set(G) - {x^u for x in L for u in U}
        if not F: continue
        V = F  # interior in discrete topology
        assert all({x^v for v in V} == V for x in L)  # C12
        v = min(V); Vp = {v}  # V' via singletons U_x = {v+x}
        W = U | Vp
        ok = all(not ({x^w for w in W} & {y^w for w in W}) for x in L for y in L if x != y)
        if not ok or W == U: cons_fail += 1
    return len(good), len(maxl), len(bad), cons_fail
for m, d in [(1,0),(1,1),(2,0),(2,1),(2,2),(3,1),(3,2),(4,1),(4,2)]:
    print(m, d, run(m, d))
