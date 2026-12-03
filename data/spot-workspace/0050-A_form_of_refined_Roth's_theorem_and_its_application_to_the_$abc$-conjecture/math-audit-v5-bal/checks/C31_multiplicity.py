# (12) with multiplicity (S={inf}, kappa=Q, x=a/c) vs (21) truncated, on a=1,b=3^(2^k)-1,c=3^(2^k) rearranged so denominator squarefree
# Put the squarefree element 1 as denominator: x = A/C with A=3^(2^k)... use a+b+c=0 convention: (a,b,c)=(3^(2^k), -(3^(2^k)-1)... )
from math import log, prod
from sympy import primefactors
for k in [3,5,7]:
    A=3**(2**k); C=-1; B=-A-C  # A+B+C=0, C=-1 squarefree
    x=(A, C)  # x=A/C
    N0=log(abs(A)); Nm1=log(abs(B)); Ninf=log(abs(C))  # multiplicity counts
    Nb0=log(prod(primefactors(abs(A)))); Nbm1=log(prod(primefactors(abs(B)))); Nbinf=0.0
    hx=log((A**2+C**2)**0.5)
    print(k, "h=",round(hx,2)," sum N (mult)=",round(N0+Nm1+Ninf,2)," sum Nbar=",round(Nb0+Nbm1+Nbinf,2)," gap h-sumNbar=",round(hx-(Nb0+Nbm1+Nbinf),2))
