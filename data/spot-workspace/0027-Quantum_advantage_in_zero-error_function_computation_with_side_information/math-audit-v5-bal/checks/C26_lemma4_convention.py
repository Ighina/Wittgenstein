# Counterexamples to Lemma 4 / Theorem 4 read literally with the paper's convention
# (Definition 4: NON-adjacent vertices get orthogonal vectors) and to the converse step C27.
import itertools, numpy as np

def confusion_graph_m(X, Y, p, f, m):
    V = list(itertools.product(X, repeat=m)); E = set()
    for a, b in itertools.combinations(V, 2):
        for y in itertools.product(Y, repeat=m):
            if np.prod([p[(a[i], y[i])] * p[(b[i], y[i])] for i in range(m)]) > 0 and \
               any(f(a[i], y[i]) != f(b[i], y[i]) for i in range(m)):
                E.add((a, b)); break
    return V, E

def zero_error(states, X, Y, p, f, m):
    # Bob, given y, must output f^(m)(x,y): possible with zero error iff states of x's with
    # p(x,y)>0 and different outputs are orthogonal (pure states here).
    V = list(itertools.product(X, repeat=m))
    for y in itertools.product(Y, repeat=m):
        S = [x for x in V if np.prod([p[(x[i], y[i])] for i in range(m)]) > 0]
        for a, b in itertools.combinations(S, 2):
            za = tuple(f(a[i], y[i]) for i in range(m)); zb = tuple(f(b[i], y[i]) for i in range(m))
            if za != zb and abs(np.vdot(states[a], states[b])) > 1e-12:
                return False
    return True

# Example A: X={0,1,2}, Y={0}, f(x,y)=x -> G^(m) complete
X, Y = [0, 1, 2], [0]; p = {(x, 0): 1/3 for x in X}; f = lambda x, y: x
for m in [1, 2]:
    V, E = confusion_graph_m(X, Y, p, f, m)
    complete = len(E) == len(V) * (len(V) - 1) // 2
    # paper-convention xi of a complete graph = 1 (no orthogonality constraint)
    one_dim = {x: np.array([1.0]) for x in V}
    print(f"A m={m}: |V|={len(V)} complete={complete}; xi_paper(G^(m))=1 -> Lemma 4 rate 0; "
          f"1-dim protocol zero-error? {zero_error(one_dim, X, Y, p, f, m)}; "
          f"needed d = {len(V)} (pairwise orthogonal), true rate = {np.log2(len(V))/m:.4f}")

# Example B: X=Y={0,1}, p(0,0)=p(1,1)=1/2, f(x,y)=x -> G edgeless, Gbar = K2
X, Y = [0, 1], [0, 1]; p = {(0, 0): .5, (1, 1): .5, (0, 1): 0, (1, 0): 0}
V, E = confusion_graph_m(X, Y, p, f, 1)
print(f"B m=1: edges of G = {E}; (0,1) in E(Gbar)")
same = {x: np.array([1.0]) for x in V}
print(f"B: d=1 protocol with rho_0 = rho_1 zero-error? {zero_error(same, X, Y, p, f, 1)}; "
      f"<psi(0),psi(1)> = {np.vdot(same[(0,)], same[(1,)])} (not orthogonal although (0,1) in E(Gbar))")
print("B: xi_paper(G) for edgeless G on 2 vertices = 2 -> Lemma 4 rate log2 2 = 1, true optimal rate 0")
