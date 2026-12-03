import itertools, random
worst=0
for n in range(1,7):
    pairs=list(itertools.combinations(range(n),2))
    for mask in range(1<<len(pairs)):
        deg=[0]*n; m=0
        for k,(i,j) in enumerate(pairs):
            if mask>>k&1: deg[i]+=1;deg[j]+=1;m+=1
        for x in range(0,n+1):
            ordered=sum(d*(d-1) for d in deg if d<=x)
            unordered=ordered//2
            assert ordered<=2*m*x and unordered<=m*x, (n,mask,x)
            if m*x: worst=max(worst,ordered/(2*m*x))
print("all n<=6 graphs, all x: ordered 2-paths <= 2mx, unordered <= mx; max ratio ordered/(2mx) =",worst)
