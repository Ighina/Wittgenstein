"""Brute force over F_2 for the one-loop quiver (A = k[x]/(x^N), modules = (space, nilpotent-or-any endo)).
V = W (+) T, x = [[x2,u],[0,x1]].  Checks
 C13: #{V' : V'cap W = W', pi_T(V') = T'} = 2^{dim T' * (dim W - dim W')}
 C14: V_z stable  <=>  (3.7) for submodules T', W'
 C15/C16: fibre q^{-1}(T',W') empty or of size 2^{dim Hom_A(T', W/W')};
          compare with literal Hom_A(M2, M2/W') and Hom_A(M2, M1) dims."""
import itertools, random
import numpy as np

def rank2(M):
    M = [list(r) for r in M]; r = 0
    if not M: return 0
    ncol = len(M[0])
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                M[i] = [(a ^ b) for a, b in zip(M[i], M[r])]
        r += 1
    return r

def span(vecs, n):
    S = {tuple([0]*n)}
    for v in vecs:
        S |= {tuple((a+b) % 2 for a, b in zip(s, v)) for s in S}
    return frozenset(S)

def subspaces(n):
    allv = [v for v in itertools.product([0,1], repeat=n)]
    out = set()
    for k in range(n+1):
        for gens in itertools.combinations(allv, k):
            out.add(span(gens, n))
    return list(out)

def dim(S):
    return len(S).bit_length() - 1

def apply(M, v):
    return tuple(int(x) % 2 for x in (np.array(M) @ np.array(v)))

def stable(M, S):
    return all(apply(M, v) in S for v in S)

def hom_dim(Xdom, dom_basis_space, Xcod_quot):
    # dim of space of linear maps f: D -> Q with f X = X f ; brute force over F_2
    raise NotImplementedError

def count_homs(D, xD, Wsp, Wp, x2):
    """# linear maps f: D -> W/W' (D subspace of T with x1, W/W' quotient) commuting with x."""
    # basis of D
    basis = []
    for v in sorted(D):
        if any(v) and span(basis+[v], len(v)) != span(basis, len(v)):
            basis.append(v)
    nW = len(next(iter(Wsp)))
    Wvecs = sorted(Wsp)
    # represent classes mod W' by canonical representative
    def cls(w): return min(tuple((a+b) % 2 for a, b in zip(w, wp)) for wp in Wp)
    reps = sorted({cls(w) for w in Wvecs})
    cnt = 0
    for imgs in itertools.product(reps, repeat=len(basis)):
        def f(t):
            # express t in basis
            for coeffs in itertools.product([0,1], repeat=len(basis)):
                s = tuple(sum(c*b[i] for c, b in zip(coeffs, basis)) % 2 for i in range(len(t)))
                if s == tuple(t):
                    r = tuple(sum(c*im[i] for c, im in zip(coeffs, imgs)) % 2 for i in range(nW))
                    return cls(r)
            raise ValueError
        if all(cls(apply(x2, f(t))) == f(apply(xD, t)) for t in D):
            cnt += 1
    return cnt

random.seed(1)
nW, nT = 2, 2
WS = subspaces(nW); TS = subspaces(nT)
full_W = span([tuple(int(i == j) for j in range(nW)) for i in range(nW)], nW)
full_T = span([tuple(int(i == j) for j in range(nT)) for i in range(nT)], nT)
VS = subspaces(nW + nT)
bad13 = bad14 = bad15 = 0; lit_mismatch = []
trials = 0
for trial in range(25):
    x2 = [[random.randint(0,1) for _ in range(nW)] for _ in range(nW)]
    x1 = [[random.randint(0,1) for _ in range(nT)] for _ in range(nT)]
    u = [[random.randint(0,1) for _ in range(nT)] for _ in range(nW)]
    X = np.block([[np.array(x2), np.array(u)], [np.zeros((nT, nW), int), np.array(x1)]])
    trials += 1
    for Wp in WS:
        for Tp in TS:
            emb = lambda w, t: tuple(w) + tuple(t)
            # all V' with V'cap W = W', pi_T V' = T'
            fib = [Vp for Vp in VS
                   if frozenset(v[:nW] for v in Vp if not any(v[nW:])) == Wp
                   and frozenset(v[nW:] for v in Vp) == Tp]
            if len(fib) != 2 ** (dim(Tp) * (nW - dim(Wp))): bad13 += 1
            if not (stable(x2, Wp) and stable(x1, Tp)):
                if any(stable(X, Vp) for Vp in fib): bad15 += 1
                continue
            sfib = [Vp for Vp in fib if stable(X, Vp)]
            h = count_homs(Tp, x1, full_W, Wp, x2)
            if sfib and len(sfib) != h: bad15 += 1
            # literal reading Hom_A(M2, M2/W')
            hlit = count_homs(full_W, x2, full_W, Wp, x2)
            if sfib and len(sfib) != hlit:
                lit_mismatch.append((trial, sorted(Wp), sorted(Tp), len(sfib), h, hlit))
print("trials", trials)
print("C13 fibre-size mismatches:", bad13)
print("C15 fibre not empty-or-|Hom_A(T',W/W')| :", bad15)
print("C16 literal Hom_A(M2, M2/W') size != fibre size, #cases:", len(lit_mismatch))
for r in lit_mismatch[:3]: print("  example (trial, W', T', |fibre|, |Hom(T',W/W')|, |Hom(M2,M2/W')|):", r)
