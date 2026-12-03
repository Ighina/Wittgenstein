# Stalks of R^q i_* V_n at the cusp of A_1 = M_{1,1}: local group Gamma_inf = {+-1} x T^Z,
# T = [[1,1],[0,1]] acting on Sym^n.  H^0 = T-invariants, H^1 = T-coinvariants (+-1 acts by (-1)^n).
import sympy as sp
def symrep(M, n):
    x, y = sp.symbols('x y')
    basis = [x**(n-k)*y**k for k in range(n+1)]
    nx = M[0,0]*x + M[1,0]*y; ny = M[0,1]*x + M[1,1]*y
    cols = []
    for b in basis:
        e = sp.Poly(sp.expand(b.subs({x: nx, y: ny}, simultaneous=True)), x, y)
        cols.append([e.coeff_monomial(bb) for bb in basis])
    return sp.Matrix(cols).T
T = sp.Matrix([[1,1],[0,1]])
for n in [0,2,4,10]:
    A = symrep(T, n) - sp.eye(n+1)
    h0 = n+1 - A.rank(); h1 = n+1 - A.rank()   # invariants / coinvariants
    sgn = (-1)**n
    h0 = h0 if sgn == 1 else 0; h1 = h1 if sgn == 1 else 0
    # stalk at xi=(inf,inf) of R^1 j'_*(V_n [x] Q):  H^1(V_n)H^0(Q) + H^0(V_n)H^1(Q)
    print(f"n={n}: H0 stalk={h0}, H1 stalk={h1}, stalk at xi of R^1 j'_*(V_n x Q) = {h1*1 + h0*1}")
