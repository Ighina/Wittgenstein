# Kronecker regular simples R_lam: k --(1,lam)--> k. Hom(R_a,R_b) = {(x,y): y*1 = 1*x, y*a = b*x}.
import sympy as sp
x,y=sp.symbols('x y')
def homdim(a,b):
    M=sp.Matrix([[ -1, 1],[ -b, a]])  # unknowns (x,y): y - x =0, a y - b x = 0
    return 2-M.rank()
vals=[0,1,2,sp.Rational(1,3),-5,sp.sqrt(2)]
for a in vals:
    print(a,[homdim(a,b) for b in vals])
