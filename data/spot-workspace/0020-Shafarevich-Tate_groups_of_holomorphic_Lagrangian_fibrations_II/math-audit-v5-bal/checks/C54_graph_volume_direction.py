# C54 toy model: real-2-dim linear "manifolds" V' (with form alpha) and V (with form beta), iso f: V'->V given by A.
# Graph Gamma = {(x, f x)} in V' x V. Parametrise by y in V: y -> (A^{-1} y, y).
# Pullback of P1*alpha + P2*beta to V is beta + (f^{-1})^*alpha  (alpha transported by f^{-1}, NOT f^*alpha).
import sympy as sp
a, b = sp.symbols('a b', positive=True)
A = sp.Matrix([[2, 1], [0, 3]])          # det 6
# 2-forms on R^2 as c*dx^dy; pullback of c*dx^dy by linear map M is c*det(M)*dx^dy
pull = lambda c, M: c*M.det()
area_true = b + pull(a, A.inv())          # beta + (f^{-1})^* alpha, integrated over unit square of V
area_paper = b + pull(a, A)               # literal 'beta + f^* alpha' read as alpha composed with f
# direct computation of the graph area density via the parametrisation y -> (A^{-1}y, y)
print("true density  (beta + (f^-1)^* alpha):", sp.simplify(area_true))
print("literal f^*alpha with alpha moved by A:", sp.simplify(area_paper))
print("equal?", sp.simplify(area_true - area_paper) == 0)
