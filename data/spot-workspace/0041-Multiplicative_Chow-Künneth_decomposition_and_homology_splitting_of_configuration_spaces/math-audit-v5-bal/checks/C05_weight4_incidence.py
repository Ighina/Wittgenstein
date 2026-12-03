# Weight-4 part of H^4(F(Sigma,3)) in the Kriz/Totaro model: coker of d: E^{2,1} -> E^{4,0}
# restricted to the H(x)H isotypic piece. Hand-derived matrix (rows: target copy with pt at
# vertex 1,2,3; cols: edges 12,13,23); s = plain swap on H(x)H (s=+1 on Sym^2 = V_2, s=-1 on Lambda^2).
# Also S_3 character on the weight-5 part by Euler characteristic, and the sign of (12) on coker.
import sympy as sp
for s, nm in ((1, 'Sym^2 H = V_2'), (-1, 'Lambda^2 H = V_11 + Q')):
    M = sp.Matrix([[1, -s, 0], [1, 0, -s], [0, 1, -s]])
    print(nm, ': rank', M.rank(), ' coker dim', 3 - M.rank(), ' left kernel', [list(v) for v in M.T.nullspace()])
# (12) on targets for V_2: pt@1 <-> pt@2 (+), pt@3 -> -s = -1
T = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, -1]])
u = sp.Matrix([[1, -1, 1]])
print('u*T =', list(u*T), ' -> (12) acts by', (u*T)[0]/u[0], 'on coker (sign rep => sigma_111)')
# weight 5: chi(H^4_w5) = [E^{3,1}] - [E^{1,2}] - [E^{5,0}] as S_3 characters on (e, transp, 3-cycle)
P3 = sp.Matrix([3, 1, 0]); s21 = sp.Matrix([2, 0, -1])
print('weight-5 S_3 character:', list(2*P3 - s21 - P3), '(trivial = sigma_3)')
