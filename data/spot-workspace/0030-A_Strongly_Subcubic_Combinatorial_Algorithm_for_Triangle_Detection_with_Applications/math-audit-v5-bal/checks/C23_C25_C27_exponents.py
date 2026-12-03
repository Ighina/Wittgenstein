import sympy as sp
m,n=sp.symbols('m n',positive=True)
x=m**sp.Rational(1,3)
print("C23:",sp.simplify(n*x**2 + m*n/x), "; m<=n^2 => m^(2/3) n <= n^(4/3) n = n^(7/3)")
x=sp.sqrt(n); print("C25:",sp.simplify(m*x + m*n/x))
d=sp.Rational(2,3); print("C27a:",1+d/2); d=sp.Rational(1,2); print("C27b:",1+d/(1+d))
# C26 balancing: low part m*D, high part with n' <= 2m/D
D,dl=sp.symbols('D delta',positive=True)
s1=sp.solve(sp.Eq(m*D, m**dl*m/D),D); print("Lemma1 part1 D=",s1,"time",[sp.simplify(m*t) for t in s1])
s2=sp.solve(sp.Eq(sp.log(m*D), sp.log(m*(m/D)**dl)),D); print("Lemma1 part2 D=",s2,"time",[sp.simplify(sp.powsimp(m*t,force=True)) for t in s2])
# floor effect: floor(m^(1/3)) >= m^(1/3)/2 for m>=1
import math
print("min floor(m^(1/3))/m^(1/3) for 1<=m<=10^6:",min(math.floor(round(k**(1/3),12))/k**(1/3) for k in range(1,10**6+1)))
