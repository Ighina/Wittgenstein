# C17/C18/C19: multi-machine DP with pointwise trimming; brute-force feasibility and insertion bound
import itertools, random
def dp(jobs, m):
    S = {tuple([0]*m)}; ins = 0; maxcnt = {}
    for p, d in jobs:
        St = set()
        for s in S:
            for k in range(m):
                if s[k] + p <= d:
                    t = list(s); t[k] += p; St.add(tuple(t))
        new = St - S
        ins += len(new)
        for x in new: maxcnt[x] = maxcnt.get(x, 0) + 1
        S = S | St
    return S, ins, max(maxcnt.values(), default=0)
def feasible_loads(jobs, m):
    # assign each job to machine 0..m-1 or tardy (-1); EDF per machine
    res = set()
    for a in itertools.product(range(-1, m), repeat=len(jobs)):
        loads = [0]*m; ok = True
        for (p, d), k in zip(jobs, a):
            if k < 0: continue
            loads[k] += p
            if loads[k] > d: ok = False; break
        if ok: res.add(tuple(loads))
    return res
random.seed(1); bad = 0; trials = 0
for trial in range(3000):
    m = random.choice([1, 2, 3]); n = random.randint(0, 5)
    jobs = sorted([(random.randint(0, 6), random.randint(0, 8)) for _ in range(n)], key=lambda x: x[1])
    S, ins, mc = dp(jobs, m)
    F = feasible_loads(jobs, m)
    dmax = max([d for _, d in jobs], default=0)
    trials += 1
    if S != F or ins > (dmax + 1)**m or mc > 1:
        bad += 1; print("BAD", m, jobs, ins, mc)
print("trials", trials, "bad", bad)
