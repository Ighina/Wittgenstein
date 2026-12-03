# k*phi(x)=sum_y k(y)phi(x-y) == sum_g k(x+g)phi(-g) on Z_N, exact integers
import random
random.seed(1); bad=0
for N in range(1,25):
    k=[random.randint(-5,5) for _ in range(N)]; p=[random.randint(-5,5) for _ in range(N)]
    for x in range(N):
        a=sum(k[y]*p[(x-y)%N] for y in range(N)); b=sum(k[(x+g)%N]*p[(-g)%N] for g in range(N))
        bad+= a!=b
print("mismatches:",bad)
