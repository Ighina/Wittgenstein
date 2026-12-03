# Linear algebra behind Lemmas 3.1.6, 3.1.8, Prop 3.1.7 (degree 4), Lemmas 3.1.9-3.1.10.
# Gal(k~/k) = Z_p^3 additively, basis (gamma, x, y). sigma: g->g+a x+b y, x->y, y->-x. J = sigma^2.
import sympy as sp, random, itertools
from sympy.matrices.normalforms import smith_normal_form
a,b=sp.symbols('a b')
S=sp.Matrix([[1,0,0],[a,0,-1],[b,1,0]])  # columns = images of gamma,x,y
J=S*S
g=sp.Matrix([1,0,0]);x=sp.Matrix([0,1,0]);y=sp.Matrix([0,0,1])
print("sigma^2 gamma =",list(J*g),"(paper: gamma x^{a-b} y^{a+b})")
print("sigma^3 gamma =",list(sp.expand(S*S*S*g)),"(paper: gamma x^{-b} y^a)")
print("J x, J y:",list(J*x),list(J*y))
# C35
Jgxa=sp.expand(J*(g+a*x)); print("J(gamma x^a) =",list(Jgxa)," paper:",list(g+a*x-(a+b)*x+(a+b)*y))
print("J(gamma x^a) - (gamma x^a) + (a+b)(x-y) =",list(sp.expand(Jgxa-(g+a*x)+(a+b)*(x-y))))
# C31: wedge coordinates in basis g^x, g^y, x^y
def wedge(u,v):
    return sp.Matrix([u[0]*v[1]-u[1]*v[0], u[0]*v[2]-u[2]*v[0], u[1]*v[2]-u[2]*v[1]]).applyfunc(sp.expand)
Ip=g;Iq=g+a*x+b*y;Ipb=sp.expand(J*g);Iqb=sp.expand(S*S*S*g)
rows=[wedge(Ip,x),wedge(Iq,y),wedge(Ipb,-x),wedge(Iqb,-y)]
K=sp.Matrix([list(r) for r in rows]); print("K =",K.tolist())
print("paper K matches:",K==sp.Matrix([[1,0,0],[0,1,a],[-1,0,a+b],[0,-1,b]]))
# numeric: coker of K over Z (proxy Z_p) = Z/(a+b)
bad=0
for A,B in itertools.product(range(-12,13),repeat=2):
    Kn=K.subs({a:A,b:B})
    snf=smith_normal_form(Kn,domain=sp.ZZ)
    d=[abs(snf[i,i]) for i in range(3)]
    if sorted(d)!=sorted([1,1,abs(A+B)]): bad+=1
print("SNF(K) == diag(1,1,a+b) failures:",bad)
# C34 / C36 checks with numbers: lattice ops over Z, check index statements
def lat(*vs): return sp.Matrix.hstack(*vs)
def index(M):  # index of column span in Z^3 (0 if not full rank)
    snf=smith_normal_form(M,domain=sp.ZZ); r=[snf[i,i] for i in range(min(snf.shape)) if snf[i,i]!=0]
    return (len(r), sp.prod([abs(t) for t in r]))
fails=[]
for A,B in itertools.product(range(-9,10),repeat=2):
    if A==0 or B==0 or A+B==0: continue
    sub={a:A,b:B}
    G=lambda v: v.subs(sub)
    H=[G(g+a*x),G(x-y)]
    # Lemma 3.1.8: H + D_l = whole (index 1), H + I_l of rank 3 (ramified)
    Ds=[[G(Ip),x],[G(Iq),y],[G(Ipb),-x],[G(Iqb),-y]]
    for D in Ds:
        if index(lat(*H,*D))!=(3,1): fails.append(('D',A,B))
        if index(lat(*H,D[0]))[0]!=3: fails.append(('I',A,B))
    if index(lat(*H,x))!=(3,1): fails.append(('quot',A,B))
    # C36: decomposition groups in Gal(k~/k_inf)=H are contained in L-subgroup <g+ax,(a+b)(x-y)>
    Lsub=[G(g+a*x),(A+B)*G(x-y)]
    for D in Ds:
        # D cap H: solve; test via index equality: rank-2 lattice H; check D∩H ⊂ Lsub by brute force on small coeffs
        for u,v in itertools.product(range(-6,7),repeat=2):
            w=u*D[0]+v*D[1]
            # w in H?  solve s(g+ax)+t(x-y)=w
            s=w[0]; t=-w[2]
            if sp.Matrix(H[0]*s+H[1]*t)==w:
                if (t % (A+B))!=0: fails.append(('split',A,B,u,v))
    # J preserves Lsub and acts as -1 on H/Lsub
    JJ=J.subs(sub)
    if not (JJ*G(x-y)==-G(x-y)): fails.append(('J',A,B))
    v=JJ*G(g+a*x)-G(g+a*x)
    if (v[2] % (A+B))!=0: fails.append(('Jg',A,B))
    # Lemma 3.1.10: when a unit-ish (here: gcd(a,b)=1 proxy), pbar,qbar unramified in k2/k1 iff a^2+b^2 !=0 (always over Z)
    if A*A+B*B==0: fails.append(('a2b2',A,B))
print("Lemma 3.1.8 / Prop 3.1.7 lattice failures:",fails[:10],len(fails))
# C33: <D_p,D_pbar> = <g,x,(a+b)y>
for A,B in [(2,3),(5,-2),(7,7),(3,-6)]:
    sub={a:A,b:B}
    M=lat(g,x,Ipb.subs(sub),-x); print((A,B),"index <D_p,D_pbar> =",index(M)," |a+b|=",abs(A+B))
