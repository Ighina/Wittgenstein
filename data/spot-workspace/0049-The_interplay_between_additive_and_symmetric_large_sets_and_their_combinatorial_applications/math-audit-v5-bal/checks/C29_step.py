import sympy as sp
t,n,a,d=sp.symbols('t n a d')
f=sp.Function('f')
def odot(x,y): return x*y - t*(x+y) + t**2 + t
P = f(d)/(n-t)            # P in F'
c = t*(t+1) - t*n + (n-t)*a
print("n odot (a+P(d)) - (c + f(d))  =", sp.simplify(odot(n, a+P) - (c+f(d))))
print("n odot (a+P(d)) - (c + P(d))  =", sp.simplify(odot(n, a+P) - (c+P)))
print("n odot (a+P(d)/n) - (c+f(d))  =", sp.simplify(odot(n, a+P/n) - (c+f(d))))
