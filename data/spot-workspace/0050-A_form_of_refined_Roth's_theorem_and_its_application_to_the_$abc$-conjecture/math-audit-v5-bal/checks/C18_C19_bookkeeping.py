import sympy as sp
q=sp.Integer(3)
h,Ninf,mQ,mxQ,hxp,Nxp0,Nxpinf,mj,Nsum=sp.symbols('h Ninf mQ mxQ hxp Nxp0 Nxpinf mj Nsum')
# C15: sum m(x,a_j) <= mQ ; C16: mQ <= mxQ + hxp - Nxp0 ; C17: hxp <= h + Nxpinf - Ninf + mj
# m(x,inf)=h-Ninf
lhs_bound = (h-Ninf) + (mxQ + (h+Nxpinf-Ninf+mj) - Nxp0)
Nx = 2*Ninf - Nxpinf + Nxp0; Sj = mj+mxQ
print("(15) RHS matches:", sp.simplify(lhs_bound-(2*h-Nx+Sj))==0)
# (16): LHS of (15) = (q+1)h - Ninf - Nsum  (m(x,a_j)=h-N(x,a_j))
ineq = (2*h-Nx+Sj) - ((q+1)*h - Ninf - Nsum)   # >= 0
target = Ninf + Nsum - Nx + Sj - (q-1)*h       # >= 0 in (16)
print("(16) equivalent:", sp.simplify(ineq-target)==0)
