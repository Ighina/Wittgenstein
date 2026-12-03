# chi(Gamma,M)=#ker(g-1)/#coker(g-1)=1 for finite M; random automorphisms g of M=(Z/p^k)^n
import random, itertools
def check(p,k,n,trials=200):
    N=p**k; elems=list(itertools.product(range(N),repeat=n))
    for _ in range(trials):
        while True:
            G=[[random.randrange(N) for _ in range(n)] for _ in range(n)]
            # endomorphism g; test ker/coker of g-1 (works for any endomorphism T=g-1)
            break
        T=[[ (G[i][j]-(1 if i==j else 0))%N for j in range(n)] for i in range(n)]
        app=lambda v: tuple(sum(T[i][j]*v[j] for j in range(n))%N for i in range(n))
        img=set(app(v) for v in elems); ker=sum(1 for v in elems if all(x==0 for x in app(v)))
        assert ker==len(elems)//len(img), (p,k,n,G)
    return True
for (p,k,n) in [(2,1,1),(2,2,2),(3,1,2),(3,2,2),(5,1,3),(2,3,2)]:
    print((p,k,n),check(p,k,n))
print("finite M => #H^0 = #H^1 => chi = 1, ord_p chi = 0 (so a finite ker/coker contributes 0 to mu)")
