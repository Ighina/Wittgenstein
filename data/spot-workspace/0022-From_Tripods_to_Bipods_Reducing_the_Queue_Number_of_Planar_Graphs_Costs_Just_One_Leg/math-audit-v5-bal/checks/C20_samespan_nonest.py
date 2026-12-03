# Claim 4.4: straight-line non-crossing layered drawing, same-span edges, layer-then-x order => no nesting.
import random
from itertools import combinations
def orient(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def cross(a,b,c,d):
    return orient(a,b,c)*orient(a,b,d)<0 and orient(c,d,a)*orient(c,d,b)<0
random.seed(1); bad=0; tested=0
for t in range(20000):
    H=random.randint(2,4); pts=[]
    for y in range(H):
        for k in range(random.randint(1,3)): pts.append((random.random(),y))
    for s in (1,2):
        cand=[(i,j) for i in range(len(pts)) for j in range(len(pts)) if pts[j][1]-pts[i][1]==s]
        if len(cand)<2: continue
        for (e,g) in combinations(cand,2):
            if set(e)&set(g): continue
            a,b=pts[e[0]],pts[e[1]];c,d=pts[g[0]],pts[g[1]]
            if cross(a,b,c,d): continue
            key=lambda p:(p[1],p[0]); tested+=1
            u,v,u2,v2=map(key,(a,b,c,d))
            if (u<u2<v2<v) or (u2<u<v<v2): bad+=1
print("pairs tested",tested,"nesting non-crossing pairs",bad)
