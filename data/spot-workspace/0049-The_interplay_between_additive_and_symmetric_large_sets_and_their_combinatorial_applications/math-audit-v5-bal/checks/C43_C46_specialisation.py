import sympy as sp
a,b,c,d,z,w,x=sp.symbols('a b c d z w x')
def odot(l,k,u,v): return l*u*v+k*(u+v)+sp.Rational(k*k-k,l)
for (l,k) in [(1,-1),(1,1)]:
    print(f"l={l},k={k}: c odot d =",sp.expand(odot(l,k,c,d)))
print("C43 residual 2*odot_{1,-1}-2(cd+c+d) =",sp.expand(2*odot(1,-1,c,d)-2*(c*d+c+d)))
print("C46 residual odot_{1,-1}-(z+w+zw) =",sp.expand(odot(1,-1,z,w)-(z+w+z*w)), " at z=w=0:", odot(1,-1,0,0),"vs",0)
# identity element e=(1-k)/l, absorbing element -k/l
for (l,k) in [(1,-1),(1,0),(-1,0),(-1,3),(2,3),(3,-2)]:
    e=sp.Rational(1-k,l); zr=sp.Rational(-k,l)
    ident=all(odot(l,k,e,v)==v for v in range(-5,6))
    absorb= zr.q==1 and all(odot(l,k,zr,v)==zr for v in range(-5,6))
    print(f"l={l},k={k}: identity e={e} works={ident}; absorbing integer element -k/l={zr}: {absorb}")
    # trivial solution of (a+b)/2 = c odot d at a=b=c=d=e
    print("   trivial sol at e:", (e+e)/2==odot(l,k,e,e))
