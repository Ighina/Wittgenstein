import itertools, sympy as sp, random
def rank2(M):
    M=[r[:] for r in M]; r=0; rows=len(M); cols=len(M[0])
    for c in range(cols):
        piv=next((i for i in range(r,rows) if M[i][c]%2),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        for i in range(rows):
            if i!=r and M[i][c]%2: M[i]=[(x+y)%2 for x,y in zip(M[i],M[r])]
        r+=1
    return r
# C03 exhaustive for 0/1 matrices with r<=3 rows, n<=4 cols
bad=0;tot=0
for r in range(1,4):
  for n in range(r,5):
    for bits in itertools.product([0,1],repeat=r*n):
      M=[list(bits[i*n:(i+1)*n]) for i in range(r)]
      if rank2(M)==r:
        tot+=1
        if sp.Matrix(M).rank()!=r: bad+=1
print("C03: full-F2-rank 0/1 matrices tested",tot,"with real rank deficit:",bad)
# converse fails (sanity): [[1,1],[1,-1]]-type over integers
print("C03 converse-direction example (real full rank, F2 rank):",rank2([[1,1,0],[0,1,1],[1,0,1]]),sp.Matrix([[1,1,0],[0,1,1],[1,0,1]]).rank())
# C04/C07 on Steane-type example: C=[7,3] doubly-even, C^perp = Hamming [7,4]
a=[1,1,1,1,0,0,0]; b=[1,1,0,0,1,1,0]; c=[1,0,1,0,1,0,1]; L=[1,1,1,1,1,1,1]
H=sp.Matrix([L,a,b,c])
print("C04 H rank over R:",H.rank(),"nullity:",7-H.rank())
sol=H.gauss_jordan_solve(sp.Matrix([1,0,0,0]))
print("C04 general real solution of Hv=e_1:",list(sol[0].T))
# C07: find k=3 rows in L_ell^perp (over F2) making 7x7 invertible over F2 and R
words=[list(w) for w in itertools.product([0,1],repeat=7) if sum(x*y for x,y in zip(w,L))%2==0]
found=None
for ext in itertools.combinations(words,3):
    M=[L,a,b,c]+list(ext)
    if rank2(M)==7:
        found=ext;break
print("C07 extension rows (F2-orthogonal to L):",found,"det over R:",sp.Matrix([L,a,b,c]+list(found)).det())
# F2-invertible => odd det => R-invertible: random check
cnt=0
for _ in range(3000):
    n=random.randint(1,6); M=[[random.randint(0,1) for _ in range(n)] for _ in range(n)]
    if rank2(M)==n: assert sp.Matrix(M).det()%2==1; cnt+=1
print("C07 F2-invertible random matrices with odd real det:",cnt,"/",cnt)
