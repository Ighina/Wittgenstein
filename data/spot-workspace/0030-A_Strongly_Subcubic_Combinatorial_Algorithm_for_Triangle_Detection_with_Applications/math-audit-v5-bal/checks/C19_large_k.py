import sys, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("ce", os.path.join(os.path.dirname(os.path.abspath(__file__)), "C19_bfsplus_counterexample.py"))
src = open(spec.origin, encoding='utf8').read().split("for k in [3, 5, 20]")[0]
ns = {}; exec(src, ns)
for k in [300, 1000]:
    order, adj, E = ns['build'](k)
    n, m = len(order), len(E); x = int(m ** (1/3))
    good = [s for s in order if ns['bfs_plus'](adj, s, 'sibling')]
    trials = math.ceil(70*n/x)
    print(f"k={k} n={n} m={m} x={x} good={good} P(fail)={(1-len(good)/n)**trials:.3e}")
