# Exhaustive check on all posets with <= 4 elements:
# C11: nonempty P not directed  =>  exist b1,b2 with no common upper bound.
# C15: (directed and finite height) <=> greatest element (finite posets: finite height automatic).
import itertools
def posets(n):
    E=list(range(n)); pairs=[(a,b) for a in E for b in E if a!=b]
    for bits in itertools.product([0,1],repeat=len(pairs)):
        R={(a,a) for a in E}|{p for p,b in zip(pairs,bits) if b}
        if any((b,a) in R for (a,b) in R if a!=b): continue
        if any((a,c) not in R for (a,b) in R for (b2,c) in R if b==b2): continue
        yield E,R
cnt=0;bad11=0;bad15=0
for n in range(1,5):
    for E,R in posets(n):
        cnt+=1
        ub=lambda S:[u for u in E if all((x,u) in R for x in S)]
        directed=all(ub(S) for k in range(0,n+1) for S in itertools.combinations(E,k))
        pair=all(ub((a,b)) for a in E for b in E)
        if (not directed) and pair: bad11+=1
        greatest=any(all((x,g) in R for x in E) for g in E)
        if directed!=greatest: bad15+=1
print("posets",cnt,"C11 failures",bad11,"C15 failures",bad15)
# C16 propositional check
ok=all(((JI and not CJI)==(D and not FH)) for D,FH in itertools.product([0,1],repeat=2)
       for JI in [D] for CJI in [D and FH])
print("C16 tautology",ok)
