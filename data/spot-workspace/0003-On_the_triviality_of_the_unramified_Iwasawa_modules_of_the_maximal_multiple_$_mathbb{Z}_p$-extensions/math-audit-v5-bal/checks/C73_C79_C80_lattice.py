# Checks for B10: C73 (N^(1) lattice), C79 (Remark 4.3.2), C80 (a-c, b+c units), C74 ramification in k^(3)/k^(2)
from sympy import symbols, Matrix, expand, factor, simplify
import itertools
a,b,c = symbols('a b c')
# sigma on basis (g,x,y,z): g->g x^a y^b z^c, x->y, y->z, z->x^{-1}
S = Matrix([[1,0,0,0],[a,0,0,-1],[b,1,0,0],[c,0,1,0]])  # columns = images
J = S**3
print("J(gamma) =", list(J[:,0].T))
A = Matrix([[a,b,c],[-c,a,b],[-b,-c,a]])
absA = (a-b+c)*((a**2+b*c)+(b**2-a*c)+(c**2+a*b))
print("det A - |A| =", expand(A.det()-absA))
g=Matrix([1,0,0,0]); X=Matrix([0,1,0,0]); Y=Matrix([0,0,1,0]); Z=Matrix([0,0,0,1])
I1=g; I2=S**4*g; I3=S**2*g; Ib1=S**3*g; Ib2=S*g; Ib3=S**5*g
print("I2",list(I2.T),"I3",list(I3.T),"Ib1",list(Ib1.T),"Ib2",list(Ib2.T),"Ib3",list(Ib3.T))
# C73 case 1
H1=[I2,Y,I3]; H2=[Ib2,Y,Ib3]   # N^(1) <-> <D2,I3>; conj <-> <Db2,Ib3>
print("J(I2)==Ib2?", expand(J*I2-Ib2).T, " J(I3)==Ib3?", expand(J*I3-Ib3).T)
M=Matrix.hstack(*(H1+H2))
# join = whole iff some 4x4 minor is a unit; compute gcd-ish: list 4x4 minors
mins=set()
for cols in itertools.combinations(range(6),4):
    mins.add(factor(M[:,list(cols)].det()))
print("case1 join 4x4 minors:", mins)
print("target: (b^2-ac)+(c^2+ab) =", factor((b**2-a*c)+(c**2+a*b)))
H1b=[I2,Z,I3]; H2b=[Ib2,Z,Ib3]
M=Matrix.hstack(*(H1b+H2b)); mins=set()
for cols in itertools.combinations(range(6),4):
    mins.add(factor(M[:,list(cols)].det()))
print("case2 join 4x4 minors:", mins, " target", factor((a**2+b*c)+(c**2+a*b)))
# C79: mod 3 with b=-a
for p in [3,5,7]:
    bad=[]
    for A_,C_ in itertools.product(range(p),repeat=2):
        B_=(-A_)%p
        v=(A_-B_+C_)*((A_**2+B_*C_)+(B_**2-A_*C_)+(C_**2+A_*B_))%p
        if p==3 and v != ((C_-A_)**3)%p: bad.append(('|A|!=(c-a)^3',A_,C_))
        if p==3 and v != (C_-A_)%p: bad.append(('|A|!=(c-a)',A_,C_))
        q=[(A_**2+B_*C_)%p,(B_**2-A_*C_)%p,(C_**2+A_*B_)%p]
        cyc = (v==0) and any(q)
        if p==3 and cyc: bad.append(('cyclic case occurs',A_,C_))
        # C80
        if any(q) and ((A_-C_)%p==0 or (B_+C_)%p==0): bad.append(('C80 fails',A_,C_))
        # also A(k)=0 case
        if v!=0 and ((A_-C_)%p==0 or (B_+C_)%p==0): bad.append(('A=0 but a-c=0',A_,C_))
    print("p",p,"violations:",bad)
print("|A| with b=-a:", factor(absA.subs(b,-a)))
