# (aI+k)^2=-I => (a^2+1)I = -(2ak+k^2) compact. Needs dim X = infinity.
# finite-dim witness: X=R^2, a=0, k=J rotation (compact since finite rank): k^2=-I.
import sympy as sp
a=sp.Integer(0); k=sp.Matrix([[0,-1],[1,0]])
print("(aI+k)^2 =", (a*sp.eye(2)+k)**2, "-> no contradiction in finite dimension")
a,b=sp.symbols('a b',real=True)
print("solve a^2+1=0 over reals:", sp.solveset(a**2+1,a,sp.S.Reals))
