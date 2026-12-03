import sympy as sp
from mpmath import mp, mpf, nsum, exp, factorial, inf
mp.dps=40
def chk(r,t,b,N):
    s=nsum(lambda n: exp(-r*t)*(r*t)**n/factorial(n)*b**(n-N+1),[N,inf])
    ub=b**(-N+1)*exp(r*t*(b-1))
    lb=exp(-r*t)*b**(-N+1)*(exp(r*t*b)-sum((r*t)**n/factorial(n)*b**n for n in range(N)))
    return s,ub,lb
for (r,t,b,N) in [(1,1,mpf('0.3'),1),(2,5,mpf('0.7'),4),(1,30,mpf('1.5'),10),(mpf('0.5'),0.1,mpf('0.05'),3)]:
    s,ub,lb=chk(r,t,b,N); print(r,t,b,N,' tail=',mp.nstr(s,15),' C18 ub=',mp.nstr(ub,15),' ub-tail>=0:',ub-s>=0,' C20 lb-tail=',mp.nstr(lb-s,5))
# C19: log(|D|(poly e^{-rt} + b^{-N+1} e^{rt(b-1)}))/t -> r(b-1)
r,b,N=1,mpf('0.3'),5
for t in [10,100,1000]:
    Q=sum(exp(-r*t)*(r*t)**n/factorial(n) for n in range(N))+b**(-N+1)*exp(r*t*(b-1))
    print('t=',t,' log(bound)/t=',mp.nstr(mp.log(Q)/t,10),' target r(b-1)=',r*(b-1))
