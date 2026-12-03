import sympy as sp
a,b,c,e=sp.symbols('a b c e')
s=a+b+c; t=a+b-c
g1=[sp.S(v) for v in [s,a*s,c*t,c*s]]; g2=[sp.S(v) for v in [0,s**2,-t**2,-t*s]]
# C94 (i): saturation of <Z, x y^e> : 3x3 minors
M=sp.Matrix([g1,g2,[0,1,e,0]])
for cols in ([0,1,2],[0,1,3],[0,2,3],[1,2,3]):
    print("minor",cols,sp.factor(M[:,cols].det()))
# printed 3x3 display (l.1312ff)
P=sp.Matrix([[s,a*s,c*t],[0,s**2,-t*s],[0,1,e]])
print("printed 3x3 det:",sp.factor(P.det()))
Pc=sp.Matrix([[s,a*s,c*t],[0,s**2,-t**2],[0,1,e]])
print("corrected (gamma,x,y) 3x3 det:",sp.factor(Pc.det()))
def sols(p):
    return [(A,B,C) for A in range(p) for B in range(p) for C in range(p)
          if (A,B,C)!=(0,0,0) and (A*A+B*C)%p==0 and (B*B-A*C)%p==0 and (C*C+A*B)%p==0]
for p in sp.primerange(3,40):
    badP=0; badPc=0; bad95=0; bad951=0; n=0
    for A,B,C in sols(p):
        n+=1
        E = 1 if (A+B)%p==0 else -1
        sub={a:A,b:B,c:C,e:E}
        if P.subs(sub).det()%p==0: badP+=1
        if Pc.subs(sub).det()%p==0: badPc+=1
        # C95 matrix <Z, x y^E, D3> mod p : rank 4 needed
        D3=[1,A-C,A+B,B+C]
        R=sp.Matrix([[x.subs(sub) for x in g1],[x.subs(sub) for x in g2],[0,1,E,0],D3,[0,0,0,1]])
        Rp=sp.Matrix(R).applyfunc(lambda z: z%p)
        from sympy.polys.matrices import DomainMatrix
        from sympy import GF
        rk=DomainMatrix.from_Matrix(Rp).convert_to(GF(p)).rank()
        if rk!=4: bad95+=1
        # C95 first part <Z, xy^E, D1> = whole
        R1=sp.Matrix([[x.subs(sub) for x in g1],[x.subs(sub) for x in g2],[0,1,E,0],[1,0,0,0],[0,1,0,0]]).applyfunc(lambda z:z%p)
        if DomainMatrix.from_Matrix(R1).convert_to(GF(p)).rank()!=4: bad951+=1
    print(p,"sols",n,"printed3x3 singular",badP,"corrected singular",badPc,"C95 p3 rank<4",bad95,"p1 rank<4",bad951)
# C95 row operations in case a+b != 0
r1=sp.Matrix([g1]); r2=sp.Matrix([g2]); r3=sp.Matrix([[0,1,-1,0]]); r4=sp.Matrix([[1,a-c,a+b,0]])
print("r1 - s r4 =",[sp.factor(x) for x in r1-s*r4])
print("r2 - s^2 r3 =",[sp.factor(x) for x in r2-s**2*r3])
# case a+b=0 mod p: substitute b=-a
sub={b:-a}
print("a+b=0: g1",[sp.expand(x.subs(sub)) for x in g1],"g2",[sp.expand(x.subs(sub)) for x in g2])
