from fractions import Fraction as F
import itertools
p=lambda x,y: F(1,10) if (y==x or y==(x+1)%5) else F(0)
f=lambda x,y: int(x==y)
print("sum p =",sum(p(x,y) for x in range(5) for y in range(5)))
E=sorted(tuple(sorted(e)) for e in itertools.combinations(range(5),2) if any(p(e[0],y)*p(e[1],y)>0 and f(e[0],y)!=f(e[1],y) for y in range(5)))
print("edges",E, "C5?", E==sorted(tuple(sorted((i,(i+1)%5))) for i in range(5)))
print("p(0,1)p(1,1)=",p(0,1)*p(1,1))
