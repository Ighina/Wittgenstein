"""C11: simulate the string operations of l. 52 under Lemma 3.1's split convention (l. 44):
split(x, i), i in [0..|x|), yields x[0..i] (inclusive, length i+1) and x(i..|x|).
"""
import random


def split(x, i):
    if not (0 <= i < len(x)):
        raise ValueError(f"split precondition i in [0..|x|) violated: i={i}, |x|={len(x)}")
    return x[: i + 1], x[i + 1:]


def ind(S, u):
    return "".join("1" if i in S else "0" for i in range(u))


def step(S, p, d, u):
    x = ind(S, u)
    xL, _ = split(x, d - p)              # x[0..d-p]  -> indicator of L (correct)
    zp, _ = split("0" * u, p)            # claimed 0^{p}, actually 0^{p+1}
    y = zp + xL                          # concat
    info = dict(len_zp=len(zp), len_y=len(y), u=u)
    try:
        t, _ = split(y, u)               # 'trim to length u'
        info["trim"] = "ok"
    except ValueError as e:
        info["trim"] = str(e)
    St = {i for i, c in enumerate(y) if c == "1"}
    true_St = {s + p for s in S if s <= d - p}
    info["shift_correct"] = St == true_St
    return info


if __name__ == "__main__":
    S = {0, 2, 3}
    print("S={0,2,3}, p=2, d=5, u=6:", step(S, 2, 5, 6))
    print("same with d=dmax=5 (u=dmax+1):", step(S, 2, 5, 6))
    # with p-split instead of 0^p from split(0^u, p-1):
    random.seed(0)
    bad_trim = bad_shift = 0
    for _ in range(500):
        u = random.randint(2, 20)
        d = random.randint(1, u - 1)
        p = random.randint(1, d)
        S = {0} | {random.randint(0, d - 1) for _ in range(3)}
        S = {s for s in S if s <= d}
        r = step(S, p, d, u)
        bad_trim += r["trim"] != "ok"
        bad_shift += not r["shift_correct"]
    print(f"500 random steps: trim split invalid in {bad_trim}, shift wrong in {bad_shift}")
