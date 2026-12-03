import sympy as sp
n,e,b,r=sp.symbols('n e b r')
I=sp.I; pi=sp.pi
lhs=b*e/(2*pi*I)*(2*pi*I)**n*(e-1)**n*r
rhs=b*(2*pi*I)**(n-1)*e*(e-1)**n*r
print("C32 identity residual:", sp.simplify(sp.powsimp(lhs-rhs,force=True)))
for nn in range(1,6):
    print(" n=",nn, sp.simplify((lhs-rhs).subs(n,nn)))
# previous step consistency: c_ij (-1)^(i+j) i! j! = b_ij e when i+j=n-1
def bij(i,j): return (-1)**(i*(i+1)//2 + j*(j+1)//2 + j*j)
for nn in range(1,8):
    for i in range(nn):
        j=nn-1-i
        c=sp.Rational((-1)**(i*(i+1)//2+j*(j+1)//2+nn-1+j*j),sp.factorial(i)*sp.factorial(j))
        assert c*(-1)**(i+j)*sp.factorial(i)*sp.factorial(j)==bij(i,j)
print("c_ij*(-1)^(i+j) i! j! == b_ij for i+j=n-1, n<=7: OK")
# (2.16) consistency with l.392 & l.378
print("2.16 vs Res formula:", sp.simplify((2*pi*I)**n/(e-1)*(e-1)**(n+1)*r-(2*pi*I)**n*(e-1)**n*r))
# C34
val=bij(0,1)*(2*pi*I)**(2-1)*3*(3-1)**2*1
print("C34: b_{0,1}=",bij(0,1)," constant =",sp.simplify(val), " equals 24*pi*I:", sp.simplify(val-24*pi*I)==0)
print("deg f~ = e(n-i)-(n+1) =",3*(2-0)-3, " deg D=(n+1)(e-2)=",3*1)
