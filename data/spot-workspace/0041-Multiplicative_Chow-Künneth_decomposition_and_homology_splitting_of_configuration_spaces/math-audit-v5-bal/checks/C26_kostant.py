# Kostant for Klingen parabolic of Sp4: Levi SL2 on coordinate e2 (root 2e2); u roots e1-e2,e1+e2,2e1.
from itertools import permutations, product
rho = (2, 1)
def length(w):  # number of positive roots sent to negative roots by w (signed perm)
    pos = [(1,-1),(1,1),(2,0),(0,2)]
    def app(v): 
        r = [0,0]
        for i in range(2): r[w[0][i]] += w[1][i]*v[i]
        return tuple(r)
    neg = 0
    for r in pos:
        x = app(r)
        if x[0] < 0 or (x[0] == 0 and x[1] < 0): neg += 1
    return neg, app
for a, b in [(4,0),(10,0),(11,1),(6,2)]:
    lr = (a+rho[0], b+rho[1]); res = {}
    for p in permutations(range(2)):
        for sg in product([1,-1], repeat=2):
            l, app = length((p, sg))
            v = app(lr); mu = (v[0]-rho[0], v[1]-rho[1])
            if mu[1] >= 0:  # M-dominant
                res.setdefault(l, []).append(mu)
    print((a,b), {q: [(f"Gm wt {m[0]}", f"Sym^{m[1]}") for m in res[q]] for q in sorted(res)})
