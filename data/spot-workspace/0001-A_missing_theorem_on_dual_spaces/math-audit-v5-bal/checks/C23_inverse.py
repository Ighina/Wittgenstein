import sympy as sp
s,t = sp.symbols('s t', real=True)
J = sp.MatrixSymbol('J',2,2)
Jm = sp.Matrix([[0,-1],[1,0]])  # J^2 = -I
I = sp.eye(2)
P = (s*I+t*Jm)*(s*I-t*Jm); Q=(s*I-t*Jm)*(s*I+t*Jm)
print("J^2=-I: (sI+tJ)(sI-tJ) =", sp.simplify(P).subs(s**2, 1-t**2).applyfunc(sp.simplify).tolist(), sp.simplify(Q-P)==sp.zeros(2))
Jp = sp.Matrix([[1,0],[0,-1]])  # J^2 = +I as printed in l.124
P2=(s*I+t*Jp)*(s*I-t*Jp)
print("J^2=+I: (sI+tJ)(sI-tJ) =", sp.simplify(P2).tolist(), " -> s^2-t^2, not I unless t=0")
