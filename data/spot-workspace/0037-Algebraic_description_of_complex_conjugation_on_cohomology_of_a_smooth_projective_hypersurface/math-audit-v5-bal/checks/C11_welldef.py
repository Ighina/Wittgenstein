# C11: is phi_C([y^i f]) = res[(-1)^i i! f Omega / G^{i+1}] well defined modulo Jac(S)?
# Witness: Fermat cubic curve, n=2, e=3, c_X = e-(n+1) = 0.
import sympy as sp
y,x0,x1,x2=sp.symbols('y x0 x1 x2')
G=x0**3+x1**3+x2**3; S=y*G; n,e=2,3; cX=e-(n+1)
gens=[sp.diff(S,v) for v in (x0,x1,x2)]+[sp.diff(S,y)]
U=y*G   # candidate element
ch=lambda mono: sp.Poly(mono,y,x0,x1,x2).monoms()
print("c_X =",cX,"; charges of y*G monomials:",{-e*m[0]+m[1]+m[2]+m[3] for m in ch(U)})
GB=sp.groebner(gens,y,x0,x1,x2,order='grevlex')
print("y*G in Jac(S):",GB.reduce(U)[1]==0)
# formula: i=1, f=G: (-1)^1 1! G Omega/G^2 = -Omega/G identically as forms
print("f*Omega/G^2 - Omega/G simplifies to:",sp.simplify(G/G**2-1/G))
# res(Omega/G) on chart x0=1: Omega = dx1^dx2, residue = dx1/(dG/dx2) restricted to curve,
# a nowhere-vanishing holomorphic differential (genus 1), so nonzero class in H^{1,0}.
g=G.subs(x0,1); print("residue form = dx1 /",sp.diff(g,x2), "(nonzero holomorphic 1-form)")
# also h=constant 1 in A_{c_X,(0)} is not in Jac(S): 
print("1 in Jac(S):",GB.reduce(sp.Integer(1))[1]==0)
