from fractions import Fraction as F
import sympy as sp
w=sp.symbols('w',positive=True)
f=2*w/(w+1)
print("d/dw =",sp.simplify(sp.diff(f,w)))  # 2/(w+1)^2 > 0, increasing
for wv in [F(2),F(2372,1000),F(23728596,10**7)]:
    v=2*wv/(wv+1); print(wv, float(v), v<=F(1407,1000))
