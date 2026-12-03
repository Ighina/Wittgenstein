# Theorem 2.3 independence-of-g test on the Fermat quartic curve (n=2, e=4, genus 3).
import itertools, sympy as sp
x0,x1,x2=X=sp.symbols('x0 x1 x2')
n,e=2,4
G=x0**4+x1**4+x2**4
J=[sp.diff(G,v) for v in X]
GB=sp.groebner(J,*X,order='grevlex')
D=sp.Matrix(3,3,lambda i,j:sp.diff(G,X[i],X[j])).det()
print("Hessian D =",sp.factor(D),"deg",sp.Poly(D,*X).total_degree(),"expected",(n+1)*(e-2))
Dn=GB.reduce(D)[1]
def r(h):
    hn=GB.reduce(sp.expand(h))[1]
    if hn==0: return sp.Integer(0)
    q=sp.cancel(hn/Dn); assert q.is_number, (hn,Dn); return q
def mons(d): return [x0**a*x1**b*x2**(d-a-b) for a in range(d+1) for b in range(d+1-a)]
def basis(d): return sorted({GB.reduce(m)[1] for m in mons(d)}-{0},key=str)
i=0; degf=e*(i+1)-(n+1); degg=e*(n-i)-(n+1)
Bf,Bg=basis(degf),basis(degg)
print("|I_0| = dim Jac-ring deg",degf,"=",len(Bf),Bf)
print("dim Jac-ring deg",degg,"=",len(Bg),Bg)
f=x0
g1=x0*x1**2*x2**2
g2=g1+x0**2*x1**2*x2
print("r_{f g1} =",r(f*g1)," r_{f g2} =",r(f*g2)," (both nonzero -> hypothesis f*g notin Jac(G) holds)")
print("g2-g1 mod Jac(G) =",GB.reduce(g2-g1)[1],"(nonzero => [y g1] != [y g2])")
# f~ = C*g/r_{fg}, C = b U_{k,gamma}/((2 pi i)^{n-1} e (e-1)^n) nonzero (Hodge-Riemann: int w^wbar !=0)
# take C=1 (any nonzero C only rescales the difference)
ft1=g1/r(f*g1); ft2=g2/r(f*g2)
print("(f~1 - f~2)/C mod Jac(G) =",GB.reduce(sp.expand(ft1-ft2))[1])
# check: both satisfy the single defining equation R(y^0 f, y h)=U_{k,gamma}, i.e. r_{f h}*K = C*K
print("r_{f f~1} =",sp.simplify(r(f*ft1)/1)," r_{f f~2} =",sp.simplify(r(f*ft2)))
# the functional h -> r_{f h} on the 3-dim deg-5 quotient has a 2-dim kernel
M=sp.Matrix([[r(f*b) for b in Bg]]); print("functional row",M,"kernel dim",len(M.nullspace()))
