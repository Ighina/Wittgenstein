# Does any real v give a transversal logical phase on Steane code for ALL alpha, i.e. v.x = l + theta for every
# computational-basis ket x of |l>_L (Eq. 5)?  Also check Eq.(6) v=(-1,1,0,0,0,0,1).
import itertools, sympy as sp
kets=[]
for l,a,b,c in itertools.product([0,1],repeat=4):
    x=[(l+a+b+c)%2,(l+a+b)%2,(l+a+c)%2,(l+a)%2,(l+b+c)%2,(l+b)%2,(l+c)%2]
    kets.append((l,(a,b,c),x))
v6=[-1,1,0,0,0,0,1]
print("Eq.(6) exponents  v.x - l (must be constant for P(alpha)_L up to global phase):")
for l,abc,x in kets: print(l,abc,x, sum(vi*xi for vi,xi in zip(v6,x))-l)
# general linear system: unknowns v1..v7, theta
A=sp.Matrix([x+[1] for l,abc,x in kets]); bvec=sp.Matrix([l for l,abc,x in kets])
aug=A.row_join(bvec)
print("rank A =",A.rank()," rank [A|b] =",aug.rank(), "-> solvable" if A.rank()==aug.rank() else "-> NO real v exists")
