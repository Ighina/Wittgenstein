import sympy as sp
L,t=sp.symbols('L t')
f={'2':1+L*t**2+L**5*t**5,'11':L*t**2,'3':1+L*t**2+L**2*t**3+L**5*t**5,'21':L*t**2+L**5*t**5,
'4':1+L*t**2+L**2*t**3+(L**5+L**3)*t**5+L**6*t**6+L**7*t**8,'31':L*t**2+L**2*t**3+L**5*t**5,
'22':L**3*t**4+(L**5+L**3)*t**5,'211':L**5*t**6+L**7*t**7,
'5':1+L*t**2+L**2*t**3+(L**5+L**3)*t**5+L**6*t**6+2*L**7*t**8,
'41':L*t**2+L**2*t**3+(L**5+L**3)*t**5+(L**6+L**4)*t**6+L**6*t**7+(L**8+2*L**7)*t**8,
'32':L**2*t**3+L**3*t**4+(L**5+L**3)*t**5+L**4*t**6+L**6*t**7+L**8*t**8+L**8*t**9,
'311':L**4*t**5+(L**5+L**4)*t**6+(L**7+L**6)*t**7+L**8*t**8,'221':L**3*t**4+L**3*t**5+L**5*t**6+L**7*t**7,
'2111':L**5*t**6+L**7*t**7}
dim={'2':1,'11':1,'3':1,'21':2,'4':1,'31':3,'22':2,'211':3,'5':1,'41':4,'32':5,'311':6,'221':5,'2111':4}
for k,v in f.items():
    n=sum(int(c) for c in k); d=3+n
    for (a,b),c in sp.Poly(v,L,t).terms():
        assert b<=2*a<=2*b or a==0 and b==0, (k,a,b)
        assert b<=4+n
    # top weight: L^d
top={}
for k,v in f.items():
    n=sum(int(c) for c in k); d=3+n
    for (a,b),c in sp.Poly(v,L,t).terms():
        if a==d: top.setdefault((n,b),0); top[(n,b)]+=c*dim[k]
print("weights in [k,2k], degree<=vcd: OK")
print("top-weight (L^{3+n}) ranks by (n,degree):",top)
