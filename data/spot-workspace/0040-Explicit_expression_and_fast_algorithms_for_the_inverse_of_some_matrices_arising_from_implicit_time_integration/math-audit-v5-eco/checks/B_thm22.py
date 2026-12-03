import sympy as sp
from sympy import Matrix
def run(cs,mode):
    n=len(cs)-1
    V=Matrix(n+1,n+1,lambda i,j:cs[j]**i); H=Matrix(n+1,n+1,lambda i,j: i if j==i-1 else 0)
    W=V.inv()*H*V
    num=sp.prod([cs[n]-cs[k] for k in range(n)])
    def b(i):
        if i==n: return 1
        if i==0 and mode=='2.9': return (-1)**n*num/sp.prod([cs[n-k]-cs[0] for k in range(n)])
        return num/((-1)**(n-i)*sp.prod([cs[i]-cs[k] for k in range(n+1) if k!=i]))
    bad=[]
    for i in range(n+1):
        for j in range(n+1):
            if i!=j:
                v=(-1)**(j-i)*b(i)/(cs[j]-cs[i])/b(j)
                if sp.simplify(v-W[i,j])!=0: bad.append((i,j))
    return bad
for cs in ([0,1,2],[0,1,2,3],[0,1,3,4],[1,2,5],[1,2,5,7],[0,1,2,3,4],[3,1,4,9,2]):
    print(cs,"n=",len(cs)-1,"(2.9):",run(cs,'2.9'),"(2.8 uniform):",run(cs,'2.8'))
