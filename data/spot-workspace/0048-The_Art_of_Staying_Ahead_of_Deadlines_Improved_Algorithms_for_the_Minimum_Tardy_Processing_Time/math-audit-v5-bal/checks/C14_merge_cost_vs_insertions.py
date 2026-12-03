# Lemma 3.2 bounds insertions |S~_j \ S_{j-1}|. An LCE-based OR merge of the truncated
# strings x_{S~_j} and x_{S_{j-1}} (length u) visits every mismatch position |S~_j Δ S_{j-1}|.
# Identity: |S~ Δ S| = 2|S~\S| + |R_{j-1}| (since |S~| = |L|). Show sum |R| can be Θ(n·D).
D=400
p=[1]*(D//2)+[D//4]*0  # placeholder
# instance: first build S = {0} ∪ [D/2..D] via one job p=D/2 then D/2 unit jobs? simpler: direct
jobs=[(D//2,D)]+[(1,D)]*(D//2)   # S becomes [0..D/2+...]: dense
jobs+= [(D,D)]*2000               # many jobs with p=D=d: L={0}, S~={D}
S={0};ins=0;mism=0;Rsum=0
for pj,dj in jobs:
    L={y for y in S if y+pj<=dj}; R={y for y in S if dj-pj<y<=dj}
    T={y+pj for y in L}
    ins+=len(T-S); mism+=len(T^S); Rsum+=len(R)
    assert len(T^S)==2*len(T-S)+len(R)
    S|=T
print('n',len(jobs),'dmax',D,'insertions',ins,'mismatches',mism,'sum|R|',Rsum)
# Variant: mismatches restricted to the window [p_j..d_j] where S~_j can live.
D=400
jobs=[(D//2,D)]+[(1,D)]*0
S={0}|set(range(D//2,D+1))
jobs=[(D//4+1,D)]*2000
ins=0;win=0
for pj,dj in jobs:
    L={y for y in S if y+pj<=dj}; T={y+pj for y in L}
    W=set(range(pj,dj+1))
    ins+=len(T-S); win+=len((T^S)&W); S|=T
print('window variant: n',len(jobs),'insertions',ins,'window mismatches',win)
