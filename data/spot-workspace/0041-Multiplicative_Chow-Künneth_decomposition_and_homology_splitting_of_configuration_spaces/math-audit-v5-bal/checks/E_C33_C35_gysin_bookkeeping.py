# Checks for C33 (status of Conj 3.16) and C35 (first pure class at (10,10)), plus
# consistency with Thm 3.13 (C30) for |lambda|<=12.  Uses classical s_k.
from sympy import Rational
def s(k):
    if k < 0 or k % 2 or k == 2: return 0
    if k % 12 == 2: return k//12 - 1
    return k//12
# cross-check s_k against q-expansion dimension of M_k via E4^i E6^j count
def dimM(k):
    return sum(1 for i in range(k//4+1) for j in range(k//6+1) if 4*i+6*j==k)
for k in range(0,200,2):
    if k>=4: assert s(k) == dimM(k)-1, k
print("s_k table:", {k:s(k) for k in range(0,32,2)})
# C33: s_{a+b+4}>0 for even a+b>=14
bad=[n for n in range(14,2000,2) if s(n+4)==0]
print("C33: even a+b>=14 with s_{a+b+4}=0:", bad)
# C35: smallest k with s_k>1, and pure classes
print("C35: smallest k with s_k>1:", min(k for k in range(200) if s(k)>1), "s_24=",s(24))
def H2_M2(a,b, S_part_killed=True):
    """H^2(M2,V_{a,b}) up to ss, from Gysin LES; returns list of (name, weight, mult).
    S_k weight k-1; Q(-n) weight 2n."""
    out=[]
    if (a+b)%2: return out
    sk=s(a+b+4)
    if a==b and a%2==0:
        # H^0(A11)(-1)=Q(-b-1); H^2(A2)=Q(-1-b)^sk; Gysin nonzero iff sk>0
        m = sk-1 if sk>0 else 0
        if m: out.append((f"Q(-{b+1})",2*(b+1),m))
    if a>b:
        # Q(-2-a) killed iff sk>0 or b==0 (Watanabe / 3.10)
        if not (sk>0 or b==0): out.append((f"Q(-{a+2})",2*(a+2),1))
        # S_{a-b+2}(-b-1): killed iff sk>0 and (assumed) Gysin nonzero; (11,1) by 3.12
        sd=s(a-b+2)
        if sd and (sk==0 or not S_part_killed):
            out.append((f"S{a-b+2}(-{b+1})",(a-b+1)+2*(b+1),sd))
    return out
def thm313(a,b):
    if a>b>0 and a+b not in (8,12): return [(f"Q(-{a+2})",)]
    if (a,b)==(10,0): return [("S12(-1)",)]
    return []
mism=[]
for n in range(0,13,2):
    for b in range(0,n//2+1):
        a=n-b
        got=[x[:1] for x in H2_M2(a,b)]
        if got!=thm313(a,b): mism.append(((a,b),got,thm313(a,b)))
print("Thm 3.13 vs LES bookkeeping mismatches (|lambda|<=12):", mism)
pure=[]
for n in range(0,80,2):
    for b in range(0,n//2+1):
        a=n-b
        for (nm,w,m) in H2_M2(a,b,S_part_killed=False):
            if w==a+b+2: pure.append(((a,b),nm,m))
print("pure-weight classes (first few):", pure[:6])
print("all pure have a=b even:", all(l[0]==l[1] and l[0]%2==0 for l,_,_ in pure))
print("H2(M2,V_{10,10}) =", H2_M2(10,10))
