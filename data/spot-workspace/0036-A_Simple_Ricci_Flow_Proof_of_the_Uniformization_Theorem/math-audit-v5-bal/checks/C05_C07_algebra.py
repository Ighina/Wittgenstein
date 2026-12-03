import sympy as sp, random
A,k,L=sp.symbols('A kappa L',positive=True)
bound=(4*sp.pi*A-k*A**2)/(4*sp.pi*A-A**2)
print("1-bound =",sp.factor(sp.simplify(1-bound)))
random.seed(0); bad=0
for _ in range(20000):
  a=random.uniform(1e-9,4*3.141592653589793-1e-9); kk=1+random.expovariate(0.3)+1e-12
  b=(4*3.141592653589793*a-kk*a*a)/(4*3.141592653589793*a-a*a)
  if not b<1: bad+=1
print("C07 random violations:",bad)
# C05: L^2>=4piA-kA^2 and Lbar^2=4piA-A^2 => (L/Lbar)^2>=bound
print("C05: L^2/Lbar^2 - bound = (L^2-(4piA-kA^2))/(4piA-A^2), denominator positive on (0,4pi):", sp.factor(4*sp.pi*A-A**2))
