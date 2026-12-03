# Lemma 3.1 parity step: (a) outer cycle split into k>=3 nonempty contiguous arcs has exactly one 1-2 edge;
# for k=2 it has two. (b) a triangle never has deg12 = 3; deg12 odd => colours {1,2,c}, c not in {1,2}.
import itertools
def outer12(sizes):
    cyc = [c+1 for c, s in enumerate(sizes) for _ in range(s)]
    n = len(cyc); return sum(sorted((cyc[i], cyc[(i+1) % n])) == [1, 2] for i in range(n))
bad = [(s, outer12(s)) for k in range(3, 7) for s in itertools.product(range(1, 4), repeat=k) if outer12(s) != 1]
print("k>=3 nonempty arcs with deg12(outer)!=1:", bad[:5], len(bad))
print("k=2 example deg12(outer) =", outer12((2, 3)))
print("k=3, P3 empty deg12(outer) =", outer12((2, 3, 0)))
for k in (3, 4, 5):
    for cols in itertools.product(range(1, k+1), repeat=3):
        d = sum(sorted(p) == [1, 2] for p in itertools.combinations(cols, 2))
        assert d != 3
        if d % 2 == 1: assert sorted(cols)[:2] == [1, 2] and sorted(cols)[2] not in (1, 2), cols
print("triangle colourings: deg12 in {0,1,2}; odd => {1,2,c}, c>2  -- OK")
