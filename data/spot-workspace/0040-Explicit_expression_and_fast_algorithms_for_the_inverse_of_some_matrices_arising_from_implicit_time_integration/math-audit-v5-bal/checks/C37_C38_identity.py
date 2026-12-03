from fractions import Fraction as F
import random
def psi(c,i):
    p=F(1)
    for k in range(len(c)):
        if k!=i: p*=c[i]-c[k]
    return p
bad=0
for trial in range(300):
    n=random.randint(1,7)
    c=random.sample(range(-30,30),n+1)
    if trial%2==0: c.sort()
    c=[F(x,random.randint(1,5)) for x in c]
    if len(set(c))<n+1: continue
    G=[[F(1) if i==k else c[i]-c[k] for k in range(n+1)] for i in range(n+1)]
    gt=[]
    for i in range(n):
        p=F(1)
        for k in range(n+1):
            if k not in (i,i+1): p*=G[i+1][k]/G[i][k]
        gt.append(-p)
        if gt[i]!=psi(c,i+1)/psi(c,i): bad+=1
    Wt=[[None]*(n+1) for _ in range(n+1)]
    for i in range(n+1):
        Wt[i][i]=F(1)
        for j in range(i+1,n+1): Wt[i][j]=Wt[i][j-1]*gt[j-1]
    for i in range(1,n+1):
        for j in range(i): Wt[i][j]=1/Wt[j][i]
    for i in range(n+1):
        for j in range(n+1):
            if Wt[i][j]!=psi(c,j)/psi(c,i): bad+=1
print("mismatches (3.10)-(3.12):",bad)
