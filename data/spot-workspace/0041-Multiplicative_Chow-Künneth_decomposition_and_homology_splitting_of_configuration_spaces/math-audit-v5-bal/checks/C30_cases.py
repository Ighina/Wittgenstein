def s(k):
    if k < 0 or k % 2 or k < 12 or k == 14: return 0
    return k//12 - 1 if k % 12 == 2 else k//12
def H2_M2(a, b):
    """H^2(M_2,V_ab) from Gysin LES: coker(G0) + ker(G1), using 3.5, 3.7, 3.9, 3.10, Watanabe,
    3.11 expectation resolved at (11,1) by 3.12."""
    out = []
    if a == b and a % 2 == 0 and s(a+b+4) > 0:
        out += [f"Q(-{1+b})"] * (s(a+b+4) - 1)
    if a > b:
        # Eisenstein summand Q(-2-a) of H^1(-1): injective iff b==0 or s_{a+b+4}>0
        if not (b == 0 or s(a+b+4) > 0): out.append(f"Q(-{a+2})")
        # cusp summand S_{a-b+2}(-1-b): killed iff s_{a+b+4}>0 (expected; proven at (11,1))
        if s(a-b+2) > 0 and s(a+b+4) == 0: out += [f"S_{a-b+2}(-{1+b})"]
    return out
def thm(a, b):
    if a > b > 0 and a+b not in (8, 12): return [f"Q(-{a+2})"]
    if (a, b) == (10, 0): return ["S_12(-1)"]
    return []
amb = []
for a in range(0, 13):
    for b in range(0, a+1):
        if (a+b) % 2 or a+b > 12: continue
        if a > b and s(a-b+2) > 0 and s(a+b+4) > 0: amb.append((a, b))
        if H2_M2(a, b) != thm(a, b): print("MISMATCH", a, b, H2_M2(a, b), thm(a, b))
print("ambiguous (s_{a-b+2}>0 and s_{a+b+4}>0, a>b, even, a+b<=12):", amb)
print("s_k:", {k: s(k) for k in range(0, 30, 2)})
print("all cases checked")
