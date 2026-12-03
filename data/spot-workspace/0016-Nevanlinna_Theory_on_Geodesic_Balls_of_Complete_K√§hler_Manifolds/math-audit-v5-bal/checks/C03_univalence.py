import sympy as sp
z=sp.symbols('z')
# S = C \ {1/2, 1}, Sform = (2z-1)dz, o = 0, L = z^2 - z
phi=2*z-1; L=sp.integrate(phi,(z,0,z))
print("L =",sp.expand(L))
print("zeros of phi:",sp.solve(phi,z),"(removed from S)")
print("zeros of L:",sp.solve(L,z),"-> only 0 lies in S = C\{1/2,1}")
a,b=sp.Rational(1,4),sp.Rational(3,4)
print("L(1/4)=",L.subs(z,a)," L(3/4)=",L.subs(z,b)," equal:",L.subs(z,a)==L.subs(z,b))
# second witness: strip |Im z|<2*pi, L = e^z - 1
import cmath,math
p=1+1j; q=1+1j-2j*math.pi
print("strip witness: |Im q|=",abs(q.imag),"<2pi;", cmath.exp(p)-1, cmath.exp(q)-1)
