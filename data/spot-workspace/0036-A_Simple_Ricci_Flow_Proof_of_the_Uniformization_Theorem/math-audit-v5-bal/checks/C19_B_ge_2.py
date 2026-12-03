import sympy as sp
A=sp.symbols('A',positive=True); pi=sp.pi
B=(A**2+(4*pi-A)**2)/(A*(4*pi-A))
print("B-2 =", sp.factor(sp.together(B-2)))   # (2A-4pi)^2/(A(4pi-A)) >= 0
print("B at A=2pi:", sp.simplify(B.subs(A,2*pi)), " limit A->0+:", sp.limit(B,A,0,'+'))
