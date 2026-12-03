# C97: (1) index of <D1,D1bar,I3> = det of (y,z)-block; (2) does
# "p3 not totally ramified in P/k" force "p3 not totally inert in PQ/P"?
# Local model: D = Gal(PQ/k)_p3 = Z_p^2 (basis x,y mod Z), H = Gal(PQ/P) = <x>,
# I = inertia = <(alpha,beta)>; local CFT for Q_p: D/I must be procyclic (I a direct summand).
import sympy as sp, itertools
a,b,c=sp.symbols('a b c')
M=sp.Matrix([[-c,a],[a+b,b+c]])
print("det block <y^-c z^a, y^(a+b) z^(b+c)> =",sp.factor(M.det()),
      " == -((a^2+bc)+(c^2+ab)) :",sp.simplify(M.det()+((a**2+b*c)+(c**2+a*b)))==0)
# brute-force: find solutions mod p of a^2+bc=b^2-ac=c^2+ab=0 with abc!=0 (p small)
for p in [3,5,7,11,13]:
    sols=[(A,B,C) for A,B,C in itertools.product(range(1,p),repeat=3)
          if (A*A+B*C)%p==0 and (B*B-A*C)%p==0 and (C*C+A*B)%p==0]
    print("p=",p,"#sols",len(sols),sols[:3])
# local example: p=3, alpha=1 (unit), beta=3 (non-unit)
p=3; alpha,beta=1,p
# I direct summand iff gcd content is unit -> min(ord) = 0
def ordp(n):
    if n==0: return 99
    k=0
    while n%p==0: n//=p;k+=1
    return k
print("I=<(1,p)> direct summand:",min(ordp(alpha),ordp(beta))==0)
print("I cap H (H=<(1,0)>) trivial:", beta!=0)          # unramified in PQ/P
print("ramified in P/k (image of I in G/H = beta Z_p nonzero):",beta!=0)
print("residue degree of p3 in P/k = p^ord(beta) =",p**ordp(beta),"(>1: 'inert' in P/k)")
# H maps injectively into D/I ~ Z_p via (u,v)->v - beta*u/alpha ; image of x = -beta
print("H -> D/I injective, image index p^ord =",p**ordp(beta),"=> p3 TOTALLY INERT in PQ/P (non-split, unramified)")
