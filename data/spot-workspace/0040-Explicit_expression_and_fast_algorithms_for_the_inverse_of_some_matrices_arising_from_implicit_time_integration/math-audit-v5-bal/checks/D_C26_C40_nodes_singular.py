import sympy as sp, random
x=sp.symbols('x')
# C26: Gauss = zeros of d^n/dx^n x^n(x-1)^n ; Radau IIA printed as d^n/dx^{n-1} x^{n-1}(x-1)^n
radauIIA={2:[sp.Rational(1,3),1],3:[(4-sp.sqrt(6))/10,(4+sp.sqrt(6))/10,1]}
for n in [2,3]:
    g=sp.Poly(sp.diff(x**n*(x-1)**n,x,n),x); print("Gauss n",n,"deg",g.degree(),sorted(sp.nroots(g)))
    rn1=sp.Poly(sp.diff(x**(n-1)*(x-1)**n,x,n-1),x)
    rn=sp.Poly(sp.diff(x**(n-1)*(x-1)**n,x,n),x)
    print(" Radau reading d^{n-1}: deg",rn1.degree(),"zeros",sorted(sp.nroots(rn1)),"known",[sp.N(v) for v in radauIIA[n]])
    print(" Radau reading d^n     : deg",rn.degree(),"zeros",sorted(sp.nroots(rn)))
# C40: W = V^-1 H V singular (det 0, nilpotent)
for n in [1,2,3,4]:
    c=[sp.Rational(random.randint(-50,50),random.randint(1,9))+k*100 for k in range(n+1)]
    H=sp.zeros(n+1)
    for i in range(1,n+1): H[i,i-1]=i
    V=sp.Matrix(n+1,n+1,lambda k,j:c[j]**k); W=V.inv()*H*V
    print("n",n,"det W =",sp.simplify(W.det())," W^(n+1)==0:",sp.simplify(W**(n+1))==sp.zeros(n+1), "rank",W.rank())
