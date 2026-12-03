import sympy as sp
x,y,t,z=sp.symbols('x y t z')
odot=lambda l,k,a,b: l*a*b+k*(a+b)+sp.Rational(1,1)*(k**2-k)/l
odt=lambda a,b: odot(1,-t,a,b)
opl=lambda a,b: a+b-t
h=lambda a: a+t
print("C09 add hom:",sp.expand(h(x+y)-opl(h(x),h(y))))
print("C09 mul hom:",sp.expand(h(x*y)-odt(h(x),h(y))))
print("C09 distributivity in (Z,+t,.t):",sp.expand(odt(x,opl(y,z))-opl(odt(x,y),odt(x,z))))
print("C10 t=0:",sp.expand(odt(x,y).subs(t,0)-x*y))
# C14: x^{-1}A in (Z,+t) = A - x + t : thick/PS notions coincide with additive (finite check of translate structure)
print("C14 translate: y in x^{-1}A iff x+y-t in A -> x^{-1}A = A-(x-t)")
# C16: 0 absorbing in (Z,.), t absorbing in (Z,.t) => principal ultrafilters are zero elements
print("t absorbing in odot_t:",sp.expand(odt(t,y)-t))
# zero ultrafilter: A in p.0^ iff {x: x*0 in A} in p iff 0 in A, independent of p (symbolic argument)
# Z* closed under odot_t? find a,b !=0 with a odot_t b == 0
for T in range(-4,5):
    w=[(a,b) for a in range(-12,13) for b in range(-12,13) if a and b and (a-T)*(b-T)+T==0]
    print("t=",T,"a,b in Z* with a odot_t b = 0:",w[:3])
