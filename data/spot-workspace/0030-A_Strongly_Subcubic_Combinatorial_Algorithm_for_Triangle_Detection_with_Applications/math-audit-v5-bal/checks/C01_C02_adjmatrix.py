import itertools, numpy as np
bad1=bad2=0; tot=0
for n in range(1,7):
    pairs=list(itertools.combinations(range(n),2))
    for mask in range(1<<len(pairs)):
        M=np.zeros((n,n),dtype=np.int64)
        for k,(i,j) in enumerate(pairs):
            if mask>>k&1: M[i,j]=M[j,i]=1
        tri=any(M[a,b] and M[a,c] and M[b,c] for a,b,c in itertools.combinations(range(n),3))
        M2=M@M; M3=M2@M; tot+=1
        if tri != any(M3[i,i]!=0 for i in range(n)): bad1+=1
        for i,j in pairs:
            lhs = M[i,j]==1 and M2[i,j]>=1
            rhs = any(M[i,j] and M[i,k] and M[j,k] for k in range(n) if k not in (i,j))
            if lhs!=rhs: bad2+=1
print("graphs",tot,"C01 failures",bad1,"C02 failures",bad2)
# loop counterexample (outside simple-graph setting): single vertex with loop
M=np.array([[1]]); print("loop graph diag M^3:",(M@M@M)[0,0],"(no triangle) -> needs simple graph")
