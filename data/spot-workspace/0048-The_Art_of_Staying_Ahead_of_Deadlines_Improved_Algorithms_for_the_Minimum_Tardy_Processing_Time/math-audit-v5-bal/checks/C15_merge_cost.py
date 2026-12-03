"""C15: count the work of the OR-merge in the new algorithm.

The merge x_{S~_j} OR x_{S_{j-1}} done "as in Fischer-Wennmann" enumerates the
positions where the two indicator strings differ (LCE jumps).  Lemma 3.2 bounds
only the insertions |S~_j \\ S_{j-1}|.  We count
  full   = |S~_j xor S_{j-1}|            (compare the two length-u strings)
  window = mismatches of x_L vs x_{S_{j-1}}[p_j..d_j]   (best-case alignment)
and the identity full = 2*ins + |R_{j-1}|.
"""
import random


def run(jobs):
    jobs = sorted(jobs, key=lambda t: t[1])
    dmax = max(d for _, d in jobs)
    S = {0}
    tot_ins = tot_full = tot_win = 0
    for p, d in jobs:
        L = {x for x in S if x <= d - p}
        R = {x for x in S if d - p < x <= d}
        St = {x + p for x in L}
        ins = len(St - S)
        full = len(St ^ S)
        assert full == 2 * ins + len(R), (full, ins, len(R))
        Sw = {x for x in S if p <= x <= d}
        win = len(St ^ Sw)
        tot_ins += ins
        tot_full += full
        tot_win += win
        S = S | St
        # sanity: S equals Lawler-Moore (S + {0,p}) cap [0..d]
    return dmax, len(jobs), tot_ins, tot_full, tot_win, max(S)


def lm_check(jobs):
    jobs = sorted(jobs, key=lambda t: t[1])
    S = {0}
    T = {0}
    for p, d in jobs:
        S = {x for x in (S | {y + p for y in S}) if x <= d}
        T = T | {x + p for x in T if x <= d - p}
        assert S == T
    return True


def family_A(D, n):
    # D unit jobs fill [0..D]; then n jobs (p=D//2, d=D) insert nothing.
    return [(1, D)] * D + [(D // 2, D)] * n


def family_B(D, n):
    # items B..B+k with deadline D: S has 0, [B..B+k], pair sums near top, sparse bottom;
    # then n jobs (p=B, d=D) -- the window comparison also pays ~|top| each time.
    B = D // 4
    k = D // 8
    return [(B + i, D) for i in range(k + 1)] + [(B, D)] * n


if __name__ == "__main__":
    for fam in (family_A, family_B):
        for D, n in [(64, 10), (64, 100), (64, 1000), (256, 1000), (1024, 1000)]:
            jobs = fam(D, n)
            lm_check(jobs[:200])
            dmax, N, ins, full, win, mx = run(jobs)
            print(f"{fam.__name__} D={D} n_extra={n} N={N}: ins={ins} (<= dmax+1={dmax+1}) "
                  f"full_mismatch={full} window_mismatch={win} N+dmax={N+dmax}")
    random.seed(1)
    worst = 0
    for _ in range(3000):
        N = random.randint(1, 8)
        jobs = [(random.randint(1, 10), random.randint(0, 20)) for _ in range(N)]
        lm_check(jobs)
        dmax, N, ins, full, win, mx = run(jobs)
        assert ins <= dmax + 1
    print("random: identity full=2ins+|R|, LM equality, ins<=dmax+1 hold on 3000 instances")
