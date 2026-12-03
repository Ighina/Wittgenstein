import sympy as sp
a,b=sp.symbols('a b')
# additive coords (gamma,x,y); s(gamma)=gamma+a x+b y, s(x)=y, s(y)=-x
S=sp.Matrix([[1,0,0],[a,0,-1],[b,1,0]])  # columns = images of gamma,x,y
g=sp.Matrix([1,0,0])
for n in range(1,5): print(n, list(sp.expand(S**n*g).T))
print("S^2 on x,y:", list((S**2)[:,1].T), list((S**2)[:,2].T))
