# Lemma 4.4.2: a,b,c mod p, not all 0, a^2+bc=b^2-ac=c^2+ab=0 => (i) abc!=0, (ii) a+b+c!=0, a+b-c!=0
import sympy as sp
a,b=sp.symbols('a b')
c=-a-b
print("c=-a-b: c^2+ab =",sp.expand(c**2+a*b)," a^2+bc =",sp.expand(a**2+b*c)," sum =",sp.factor(c**2+a*b+a**2+b*c))
c=a+b
print("c=a+b: c^2+ab =",sp.expand(c**2+a*b)," a^2+bc =",sp.expand(a**2+b*c)," diff =",sp.factor((c**2+a*b)-(a**2+b*c)))
for p in sp.primerange(3,60):
    sols=[(A,B,C) for A in range(p) for B in range(p) for C in range(p)
          if (A,B,C)!=(0,0,0) and (A*A+B*C)%p==0 and (B*B-A*C)%p==0 and (C*C+A*B)%p==0]
    bad=[s for s in sols if 0 in s or (s[0]+s[1]+s[2])%p==0 or (s[0]+s[1]-s[2])%p==0]
    nab0=sum(1 for s in sols if (s[0]+s[1])%p==0)
    print(p,"#sols",len(sols),"#(a+b=0)",nab0,"violations",bad[:3])
