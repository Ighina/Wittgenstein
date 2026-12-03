# C20 (and C15): with trimming, the bitwise OR of x_{S~_j} and x_{S_{j-1}} done FW-style
# (enumerate every mismatch position via LCE) costs sum_j |S~_j xor S_{j-1}|, which is NOT
# bounded by the insertion count sum_j |S~_j \ S_{j-1}| of Lemma 3.2 / 4.1.
def run(jobs, u):
    S = {0}; ins = 0; mism = 0; mism_window = 0
    for p, d in jobs:
        L = {s for s in S if s <= d - p}
        St = {s + p for s in L}
        ins += len(St - S)
        mism += len(St ^ S)                                   # whole string [0..u)
        mism_window += len(St ^ {s for s in S if p <= s <= d})  # only window [p..d]
        S |= St
    return ins, mism, mism_window
for D in [20, 40, 80]:
    h = D // 2
    jobs = [(q, D) for q in range(D - h + 1, D + 1)]   # builds S = {0} U (D-h..D]
    base = run(jobs, D + 1)
    n2 = 10 * D
    jobs2 = jobs + [(h, D)] * n2                        # many jobs of size h, deadline D
    ins, mism, mw = run(jobs2, D + 1)
    print(f"D={D} n={len(jobs2)} insertions={ins} (<= D+1={D+1}) mismatches={mism} window_mismatches={mw}")
