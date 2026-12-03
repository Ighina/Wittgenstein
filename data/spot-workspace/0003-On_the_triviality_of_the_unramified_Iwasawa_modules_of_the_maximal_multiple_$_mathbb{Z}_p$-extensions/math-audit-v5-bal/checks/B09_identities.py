# C65/C66/C67/C69/C68 symbolic and mod-p checks
import sympy as sp, itertools
a,b,c=sp.symbols('a b c')
K=2*(a+b)*((a+b)**2+3*c**2)
print("K def ok:", sp.expand((a+b+c)**3+(a+b-c)**3-K)==0)
# C65/C66: c=b-a
Ks=sp.expand(K.subs(c,b-a))
print("C66 |K|-8(a+b)(a^2-ab+b^2):", sp.expand(Ks-8*(a+b)*(a**2-a*b+b**2)))
print("C65 literal |K|-8(a+b)(a-ab+b^2):", sp.factor(sp.expand(Ks-8*(a+b)*(a-a*b+b**2))))
for e in [a**2+b*c, b**2-a*c, c**2+a*b]:
    print("  minor at c=b-a minus (a^2-ab+b^2):", sp.expand(e.subs(c,b-a)-(a**2-a*b+b**2)),
          "| minus literal (a-ab+b^2):", sp.expand(e.subs(c,b-a)-(a-a*b+b**2)))
# literal witness a=2,b=0,c=-2 over Z/5
p=5; A,B=2,0; C=(B-A)%p
print("witness p=5 a=2 b=0 c=b-a:", "|K| mod p=",int(K.subs({a:A,b:B,c:C}))%p, " 8(a+b)(a-ab+b^2) mod p=",(8*(A+B)*(A-A*B+B*B))%p,
      " a^2+bc mod p=",(A*A+B*C)%p," a-ab+b^2 mod p=",(A-A*B+B*B)%p)
# C66 conclusion: for p odd, a-b+c=0, a+b!=0, dim A/p<=1 (i.e. not all minors 0 unless a=b=c=0) => K!=0
for p in [3,5,7,11]:
    bad=0
    for A_,B_ in itertools.product(range(p),repeat=2):
        C_=(B_-A_)%p
        if (A_+B_)%p==0: continue
        mins=[(A_*A_+B_*C_)%p,(B_*B_-A_*C_)%p,(C_*C_+A_*B_)%p]
        dim2 = all(m==0 for m in mins) and any(v%p for v in (A_,B_,C_))
        if dim2: continue
        if int(K.subs({a:A_,b:B_,c:C_}))%p==0: bad+=1
    print("C66 p=%d failures:"%p,bad)
# C67
S1=(a**2+b*c)+(c**2+a*b); S2=(b**2-a*c)+(c**2+a*b)
Kr=sp.expand(K - 2*(a+b)*c*(a-b+c))
# K - 2(a+b)c(a-b+c) should lie in ideal (S1,S2)
G=sp.groebner([S1,S2],a,b,c,order='lex')
print("C67 remainder of K-2(a+b)c(a-b+c) mod (S1,S2):", G.reduce(Kr)[1])
print("C67 identity K = 2(a+b)c(a-b+c) + 2(a+b)(S1+S2)?", sp.expand(K-2*(a+b)*c*(a-b+c)-2*(a+b)*(S1+S2)))
for p in [3,5,7,11,13]:
    bad=0;vac=0
    for A_,B_,C_ in itertools.product(range(p),repeat=3):
        if (A_-B_+C_)%p==0 or (A_+B_)%p==0: continue
        if (A_*A_+B_*C_+C_*C_+A_*B_)%p or (B_*B_-A_*C_+C_*C_+A_*B_)%p: continue
        vac+=1
        if int(K.subs({a:A_,b:B_,c:C_}))%p==0: bad+=1
    print("C67 p=%d instances=%d failures=%d"%(p,vac,bad))
# C69
u1=sp.Matrix([1,1,0]); u2=sp.Matrix([1,0,-1])
vI2=sp.Matrix([-b-c,a-c,a+b]); vI3=sp.Matrix([a-c,a+b,b+c])
S=(a**2+b*c)+(b**2-a*c)+(c**2+a*b)
print("C69 eq1:", sp.expand(vI2-((a-c)*u1-(a+b)*u2)).T)
print("C69 eq2:", sp.expand(vI3-((a+b)*u1-(b+c)*u2)).T)
print("C69 eq3:", sp.expand((a+b)*u2-((a-c)*u1-vI2)).T)
print("C69 eq4:", sp.expand((a+b)*vI3-(S*u1+(b+c)*vI2)).T)
M=sp.Matrix([[a-c,-(a+b)],[a+b,-(b+c)]])
print("C68 index det in basis (xy,xz^-1):", sp.expand(M.det()-S))
# C68(ii): barred inertia mod <xy,xz^-1> via functional phi(u)=u1-u2+u3
phi=lambda v: sp.expand(v[0]-v[1]+v[2])
for name,v in [("Ibar1",(a-b-c,a+b-c,a+b+c)),("Ibar2",(a,b,c)),("Ibar3",(-b,-c,a)),("I2",tuple(vI2)),("I3",tuple(vI3))]:
    print("  phi(%s)="%name, phi(v))
# A matrix det (C57 dependency)
Am=sp.Matrix([[a,b,c],[-c,a,b],[-b,-c,a]])
print("det A - (a-b+c)S:", sp.expand(Am.det()-(a-b+c)*S))
