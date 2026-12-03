import sympy as sp
# X = R^2 (any norm), J = rotation by 90 deg; adjoint on X^dagger = R^2 is the transpose
J = sp.Matrix([[0,-1],[1,0]])
J2 = J*J
print("J^2 =", J2.tolist())
print("(J^2)^dagger = (J^2)^T =", J2.T.tolist(), " equals -I:", J2.T == -sp.eye(2))
print("J^2 == I ?", J2 == sp.eye(2), "  J^2 == -I ?", J2 == -sp.eye(2))
# general: injectivity of T -> T^dagger gives (J^2)^dagger = -I = (-I)^dagger => J^2 = -I
a,b,c,d = sp.symbols('a b c d', real=True)
G = sp.Matrix([[a,b],[c,d]])
sol = sp.solve(list((G*G).T + sp.eye(2)), [a,b,c,d], dict=True)
print("all real 2x2 J with (J^2)^T=-I satisfy J^2=I ?", all(sp.simplify((G*G).subs(s) - sp.eye(2)) == sp.zeros(2) for s in sol), "; #families:", len(sol))
