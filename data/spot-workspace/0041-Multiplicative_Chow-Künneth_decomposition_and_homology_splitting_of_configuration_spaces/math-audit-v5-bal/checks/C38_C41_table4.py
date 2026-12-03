import sympy as sp
L,t=sp.symbols('L t')
T3={'0':1,'1':1+L*t**2,'2':1-L*t+(L**2+L)*t**2-(L**3+L**2)*t**3+L**3*t**4-L**4*t**5,
'11':L*t**2-L**2*t**3+L**3*t**4-L**4*t**5,'3':1-L*t+(L**2+L)*t**2-L**3*t**3-L**5*t**6,
'21':L*t**2-L**2*t**3+L**3*t**4-L**4*t**5,'111':0}
N={'4':1-L*t+(L**2+L)*t**2-L**3*t**3+L**3*t**5-(L**5+L**4)*t**6+L**5*t**7,
'31':L*t**2-(L**5-L**4)*t**6,
'22':L**3*t**4-(L**4-L**3)*t**5+(L**5-L**4)*t**6-(L**6-L**5)*t**7,
'211':0,'1111':0,
'5':1-L*t+(L**2+L)*t**2-L**3*t**3+L**3*t**5-(L**5+L**4)*t**6+2*L**5*t**7,
'41':L*t**2+L**3*t**5-(L**5-L**4)*t**6+L**5*t**7+L**6*t**8,
'32':L**2*t**3+L**3*t**5+L**4*t**6-(L**6-L**5)*t**7+L**6*t**8,
'311':L**4*t**5-(L**5-2*L**4)*t**6+(L**6-L**5)*t**7-(L**7-L**6)*t**8,
'221':L**3*t**4-(L**4-L**3)*t**5+(L**5-L**4)*t**6-(L**6-2*L**5)*t**7,
'2111':0,'11111':0}
D=(1-L*t)*(1+L*t)
print("== divisibility by (1-Lt)(1+Lt) and by each factor")
for k,v in N.items():
    v=sp.expand(v)
    if v==0: print(k,'zero -> h=0 polynomial'); continue
    print(k,'rem D:',sp.rem(v,sp.expand(D),t)!=0,' at t=1/L:',sp.simplify(v.subs(t,1/L)),' at t=-1/L:',sp.simplify(v.subs(t,-1/L)))
print("== series of h (Table 4) up to t^12")
for k,v in N.items():
    s=sp.series(v/D,t,0,13).removeO()
    print(k, sp.collect(sp.expand(s),t))
print("== (-1)^i sign pattern check, Table3")
for k,v in T3.items():
    p=sp.Poly(sp.expand(v),t)
    bad=[(m[0],c) for m,c in zip(p.monoms(),p.coeffs()) if sp.Poly(c*(-1)**m[0],L).coeffs() and min(sp.Poly(c*(-1)**m[0],L).coeffs())<0]
    print(k,bad)
