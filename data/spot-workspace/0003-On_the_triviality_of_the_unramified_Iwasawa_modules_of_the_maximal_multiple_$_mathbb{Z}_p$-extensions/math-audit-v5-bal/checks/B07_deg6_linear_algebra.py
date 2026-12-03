# Checks for C50, C51, C52, C53, C54, C55 (degree-6 section 4.1); basis order (gamma,x,y,z)
import sympy as sp, itertools
a,b,c=sp.symbols('a b c')
# s on columns: s(g)=g+a x+b y+c z, s(x)=y, s(y)=z, s(z)=-x
S=sp.Matrix([[1,0,0,0],[a,0,0,-1],[b,1,0,0],[c,0,1,0]])
g=sp.Matrix([1,0,0,0])
claims={1:(a,b,c),2:(a-c,a+b,b+c),3:(a-b-c,a+b-c,a+b+c),4:(-b-c,a-c,a+b),5:(-b,-c,a)}
v=g
for k in range(1,7):
    v=sp.expand(S*v)
    if k in claims:
        print('C50 s^%d(gamma)'%k, list(v[1:]), 'matches paper:', all(sp.expand(v[i+1]-claims[k][i])==0 for i in range(3)))
    else: print('s^6(gamma)=',list(v))
print('C50 s^3 on X = -1:', sp.simplify((S**3)[1:,1:]+sp.eye(3))==sp.zeros(3))
# C52
A=sp.Matrix([[a,b,c],[-c,a,b],[-b,-c,a]])
detA=sp.expand(A.det()); absA=sp.expand((a-b+c)*((a**2+b*c)+(b**2-a*c)+(c**2+a*b)))
print('C52 det A =',detA,'; |A|-det =',sp.expand(detA-absA))
# C53: coker of 4x4 A' : dim_Fp coker/p = 4 - rank(A' mod p)
def rank_mod(M,p):
    return sp.Matrix(M).rank(iszerofunc=lambda e: e%p==0) if False else int(sp.Matrix(M).applyfunc(lambda e: e%p).rank()) 
from sympy import GF
from sympy.polys.matrices import DomainMatrix
def rk(M,p):
    return DomainMatrix([[GF(p)(int(e)) for e in row] for row in M],(len(M),len(M[0])),GF(p)).rank()
bad53=[];bad54=[]
for p in [3,5,7,11]:
    for A_,B_,C_ in itertools.product(range(p),repeat=3):
        Ap=[[1,0,0,0],[0,A_,B_,C_],[0,-C_,A_,B_],[0,-B_,-C_,A_]]
        r4=rk(Ap,p); dimcok=4-r4
        r3=rk([[A_,B_,C_],[-C_,A_,B_],[-B_,-C_,A_]],p)
        assert r3==r4-1
        # paper's C53 mapping rank 3->dim0, 2->dim1, 1->dim2
        pm={3:0,2:1,1:2}
        if pm.get(r4)!=dimcok: bad53.append((p,A_,B_,C_,r4,dimcok))
        sub={'a':A_,'b':B_,'c':C_}
        D=int(absA.subs(sub))%p
        q=[int(e.subs(sub))%p for e in (a**2+b*c,b**2-a*c,c**2+a*b)]
        i_=(D!=0); ii_=(D==0 and any(q)); iii_=(not any(q) and any((A_,B_,C_)))
        if i_!=(dimcok==0) or ii_!=(dimcok==1) or iii_!=(dimcok==2): bad54.append((p,A_,B_,C_,dimcok))
print('C53 instances where paper rank->A(k) mapping fails (first 5):',bad53[:5],'count',len(bad53))
print('C54 mismatches of (i)-(iii) vs true dim of coker:',bad54[:5],len(bad54))
# all 2x2 minors of A vs the three quantities
mins=set()
for r in itertools.combinations(range(3),2):
    for cc in itertools.combinations(range(3),2):
        mins.add(sp.factor(sp.expand(A.extract(list(r),list(cc)).det())))
print('C54 2x2 minors of A:',mins)
# C51 join <D1,D2> with D1=<g,x>, D2=<g x^{-b-c} y^{a-c} z^{a+b}, y>
print('C51 join: z-exponent after reducing by g,x,y:', claims[4][2], ' ; with (4.1) labelling D2=<s(g),y>: z-exp', claims[1][2])
# C55
M1=sp.Matrix([[a,c],[-b-c,a+b]]); M2=sp.Matrix([[b,c],[a-c,a+b]])
print('C55 det1-claim',sp.expand(M1.det()-((a**2+b*c)+(c**2+a*b))),' det2-claim',sp.expand(M2.det()-((b**2-a*c)+(c**2+a*b))))
# Dbar1 in <I2,Ibar2> mod gamma: (a-b-c,a+b-c,a+b+c) == s^4+s^1 ?
print('C55 Ibar1 = I2 + Ibar2 mod gamma:', [sp.expand(claims[3][i]-claims[4][i]-claims[1][i]) for i in range(3)])
