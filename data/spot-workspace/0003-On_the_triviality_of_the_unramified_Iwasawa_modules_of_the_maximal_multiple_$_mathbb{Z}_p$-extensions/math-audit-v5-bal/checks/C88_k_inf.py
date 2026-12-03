# (4.5): H=<gamma x^{a-c}, x y^-1 z, x y>  vs  H'=<J(gamma)gamma, x y^-1 z, x y>
import sympy as sp
a,b,c=sp.symbols('a b c')
h1=sp.Matrix([1,a-c,0,0]); h2=sp.Matrix([0,1,-1,1]); h3=sp.Matrix([0,1,1,0])
w=sp.Matrix([2,a-b-c,a+b-c,a+b+c])   # J(gamma)gamma
Jg=sp.Matrix([1,a-b-c,a+b-c,a+b+c])
l=sp.symbols('l0:3')
def solve(v,gens):
    M=sp.Matrix.hstack(*gens); return sp.solve(list(M*sp.Matrix(l)-v),l,dict=True)
print("J(gamma)gamma in H ?",solve(w,[h1,h2,h3]))
# with exact a+b=0
print("same with b=-a:",solve(w.subs(b,-a),[h1.subs(b,-a),h2,h3]))
# J(h1) = J(gamma) x^{-(a-c)}
Jh1=Jg-sp.Matrix([0,a-c,0,0])
print("J(h1)+h1 in H (needed for J=-1 on quotient)?",solve(Jh1+h1,[h1,h2,h3]))
print("H' saturated: minor(gamma,x,y) =",sp.Matrix.hstack(w,h2,h3)[[0,1,2],:].det())
# H' inside the k_m group: w - 2h1 - c h2
print("w-2h1-c*h2 =",list(sp.expand(w-2*h1-c*h2)))
# numeric instance p=3, a=1,b=2,c=0 (a+b=3, m=1): a-c=1, b+c=2 units
sub={a:1,b:2,c:0}
print("instance a=1,b=2,c=0: J(gamma)gamma in H?",solve(w.subs(sub),[h1.subs(sub),h2,h3]))
