# Degree 6: orbit of D_1=<gamma> x <x> under sigma (sigma x=y, y=z, z=-x; sigma gamma = gamma + a x + b y + c z)
# Which sigma^j(p1) carries which inertia generator, and what <D_1, D_T2> is for the two choices of p2.
import sympy as sp
a,b,c=sp.symbols('a b c')
M=sp.Matrix([[0,0,-1],[1,0,0],[0,1,0]])  # columns: images of x,y,z in basis (x,y,z)
v=sp.Matrix([a,b,c])
x=sp.Matrix([1,0,0])
for j in range(6):
    S=sp.zeros(3,3)
    for i in range(j): S+=M**i
    inert=(S*v).applyfunc(sp.expand); dec=(M**j*x)
    print(f"sigma^{j}(p1): inertia gamma+{list(inert)}, X-part {list(dec)}")
# <D1, D_q> modulo <gamma, x>: quotient of Z_p^2 (y,z) by the images
def quot(j):
    S=sp.zeros(3,3)
    for i in range(j): S+=M**i
    inert=S*v; dec=M**j*x
    # D1 = <gamma, x>; subtract gamma -> generators in (y,z): inert[1:], dec[1:]
    G=sp.Matrix([[inert[1],inert[2]],[dec[1],dec[2]]])
    return sp.factor(G.det()), list(G)
print("T={p1, sigma(p1)}  (paper (4.1): P2 := sigma(P1)) ->", quot(1))
print("T={p1, sigma^4(p1)} (Lemma 4.1.4 / Cor 4.1.5 D_2) ->", quot(4))
# numeric witness: p=5, (a,b,c)=(2,1,5)
p=5; A=(2,1,5)
sub={a:A[0],b:A[1],c:A[2]}
det=(a-b+c)*((a**2+b*c)+(b**2-a*c)+(c**2+a*b))
print("witness",A,"|A| mod 5 =",det.subs(sub)%p,"a+b mod 5 =",(A[0]+A[1])%p,"c mod 5 =",A[2]%p,
      "Lemma4.1.7 quantities:",((a**2+b*c)+(c**2+a*b)).subs(sub),((b**2-a*c)+(c**2+a*b)).subs(sub))
