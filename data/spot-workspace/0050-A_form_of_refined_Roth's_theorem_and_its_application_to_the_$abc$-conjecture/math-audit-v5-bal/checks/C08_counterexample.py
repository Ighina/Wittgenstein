# Theorem 1.6 counterexample: a=1 (squarefree, no prime factors), b=3^(2^k)-1, c=3^(2^k)
from sympy import primefactors, factorint, gcd
from math import prod, log
def rad(n): return prod(primefactors(abs(n)))
print("family a=1, b=3^(2^k)-1, c=3^(2^k)")
for k in range(1,9):
    c=3**(2**k); a=1; b=c-a
    assert a+b==c and gcd(a,b)==1 and gcd(b,c)==1 and gcd(a,c)==1
    r=rad(a*b*c); v2=factorint(b)[2]
    print(k, "v2(b)=",v2, "max/rad =", float(c/r), " lower bound 2^(k+1)/3 =", 2**(k+1)/3)
# triple with squarefree element a=2 >1
a,b,c=2,3**10*109,23**5
assert a+b==c and gcd(a,b)==1
print("2+3^10*109=23^5: a squarefree, max/rad =", c/rad(a*b*c))
# family with the largest element squarefree? check c = 3^(2^k)+... skip
# also family with a=-1 written as -1 + 3^(2^k) = 3^(2^k)-1 : b squarefree? not needed
