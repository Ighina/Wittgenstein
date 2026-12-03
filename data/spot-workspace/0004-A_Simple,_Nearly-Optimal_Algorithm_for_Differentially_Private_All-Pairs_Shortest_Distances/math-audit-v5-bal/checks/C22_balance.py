import sympy as sp, math
n,L,g=sp.symbols('n L gamma',positive=True)
s=n**sp.Rational(1,3)/L**sp.Rational(2,3)
t1=sp.simplify(s*L**sp.Rational(3,2))
t2=sp.simplify(sp.sqrt(n/s)*L**sp.Rational(3,2))
print("s*L^1.5 =",t1,"  sqrt(n/s)*L^1.5 =",t2)
print("2sn =",sp.simplify(2*s*n))
# numeric: ratio of term(1) to n^(1/3) L^(11/6) log(1/g)
worst=0
for N in [2,3,5,10,100,1e4,1e8,1e16,1e32]:
  for G in [0.5,0.1,1e-3,1e-9]:
    for lg in (math.log,math.log2):
      Lv=lg(N); sv=N**(1/3)/Lv**(2/3)
      a=sv*Lv**1.5*lg(2*sv*N/G); b=N**(1/3)*Lv**(11/6)*lg(1/G)
      worst=max(worst,a/b)
print("max ratio term1/target:",worst)
# Theorem 3.2 balancing
D=sp.symbols('D',positive=True)
s2=sp.sqrt(n)/(L*sp.sqrt(D))
print("T3.2 term5 (w/o log(2sn/g)):",sp.simplify(sp.sqrt(s2)*L**sp.Rational(3,2)*sp.sqrt(D)))
print("T3.2 term2:",sp.simplify(sp.sqrt(n/s2)*L**sp.Rational(3,2)))
