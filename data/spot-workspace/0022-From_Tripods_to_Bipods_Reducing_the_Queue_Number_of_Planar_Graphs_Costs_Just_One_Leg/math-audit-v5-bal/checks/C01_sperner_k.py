# Lemma 3.1 (k-colour Sperner variant): random Delaunay triangulations, hull = outer face,
# hull split into k nonempty contiguous monochromatic arcs P1..Pk (cyclic order), interior coloured
# arbitrarily from {1..k}. Check there is an inner triangle with colours 1,2 and a third colour not in {1,2}.
# Also show the claim fails if some P_i is allowed to be empty (k=3, P3 empty).
import numpy as np, itertools, random
from scipy.spatial import Delaunay, ConvexHull
rng = np.random.default_rng(1)
def check(n_int, n_hull, k, allow_empty=False, trials=200):
    bad = 0
    for _ in range(trials):
        ang = np.sort(rng.uniform(0, 2*np.pi, n_hull))
        hull = np.c_[np.cos(ang), np.sin(ang)]
        w = rng.dirichlet(np.ones(n_hull), n_int) if n_int else np.zeros((0, n_hull))
        inner = w @ hull
        pts = np.vstack([hull, inner])
        tri = Delaunay(pts)
        assert set(ConvexHull(pts).vertices) == set(range(n_hull)), 'hull mismatch'
        # hull vertices are 0..n_hull-1 in cyclic order
        if allow_empty:
            sizes = [n_hull] + [0]*(k-1)  # only placeholder
            cuts = sorted(rng.choice(range(0, n_hull+1), k-1, replace=True))
        else:
            cuts = sorted(rng.choice(range(1, n_hull), k-1, replace=False))
        b = [0] + list(cuts) + [n_hull]
        col = {}
        for c in range(k):
            for v in range(b[c], b[c+1]): col[v] = c+1
        for v in range(n_hull, len(pts)): col[v] = int(rng.integers(1, k+1))
        ok = any(sorted([col[a], col[bb]]) == [1, 2] and col[c] not in (1, 2)
                 for t in tri.simplices for (a, bb, c) in itertools.permutations(t))
        if not ok: bad += 1
    return bad
for k in (3, 4, 5):
    for nh in (k, k+1, 8):
        for ni in (0, 1, 3, 10):
            print(f"k={k} hull={nh} interior={ni} failures={check(ni, nh, k)}")
# empty-arc reading: k=3, colours only 1 and 2 on hull, interior only 1/2
tri_fail = 0
for _ in range(50):
    ang = np.sort(rng.uniform(0, 2*np.pi, 5)); pts = np.c_[np.cos(ang), np.sin(ang)]
    t = Delaunay(pts); col = {0:1,1:1,2:2,3:2,4:2}
    if not any(sorted([col[a],col[b]])==[1,2] and col[c] not in (1,2) for s in t.simplices for (a,b,c) in itertools.permutations(s)):
        tri_fail += 1
print("k=3 with P3 empty (pentagon coloured 1,1,2,2,2): failures", tri_fail, "/ 50")
