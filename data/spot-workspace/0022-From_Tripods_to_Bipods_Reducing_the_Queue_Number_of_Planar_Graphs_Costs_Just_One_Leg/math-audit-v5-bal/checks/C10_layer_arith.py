# C10: triangle t1,t2,t3 at layers i1,i2,i3 (pairwise |diff|<=1); v_y placed at i1+1.
import itertools
ok=bad=0; fails=[]
for i1,i2,i3 in itertools.product(range(0,6),repeat=3):
    if max(abs(i1-i2),abs(i1-i3),abs(i2-i3))>1: continue
    prem = i2>=i3 and i2>=i1 and i1<=i3
    good = all(abs(x-(i1+1))<=1 for x in (i1,i2,i3)) and min(i1,i2,i3)==i1
    stated = (i2-1<=i1 and i3-1<=i1 and i1<=i2 and i1<=i3)
    if prem:
        ok+= good and stated; bad+= not(good and stated)
    elif not good: fails.append((i1,i2,i3))
print("under paper premise: ok",ok,"bad",bad)
print("without the i2>=i1 premise (only i1<=i3), failing triples (first 5):",[f for f in fails if f[0]<=f[2]][:5])
# fix: attach to the min-layer vertex
print("fix (v_y at min+1) always respects layering:",all(all(abs(x-(min(t)+1))<=1 for x in t) for t in itertools.product(range(6),repeat=3) if max(t)-min(t)<=1))
