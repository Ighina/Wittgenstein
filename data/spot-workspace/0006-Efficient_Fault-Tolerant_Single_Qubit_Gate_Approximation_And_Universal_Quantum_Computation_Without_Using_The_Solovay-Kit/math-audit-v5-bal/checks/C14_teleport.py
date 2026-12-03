import sympy as sp
a,b,al=sp.symbols('a b alpha')
P=lambda t: sp.Matrix([[1,0],[0,sp.exp(sp.I*t)]])
X=sp.Matrix([[0,1],[1,0]])
psi=sp.Matrix([a,b]); th=sp.Matrix([1,sp.exp(sp.I*al)])/sp.sqrt(2)
st=sp.kronecker_product(psi,th)  # order: data, ancilla
# CNOT control=ancilla(qubit2), target=data(qubit1)
CN=sp.zeros(4); 
for d in range(2):
    for s in range(2):
        CN[2*((d+s)%2)+s,2*d+s]=1
st=CN*st
for m in range(2):
    anc=sp.Matrix([st[2*m+0],st[2*m+1]])
    if m==1: anc=X*anc
    tgt=P(al)*psi if m==0 else P(-al)*psi
    ratio=sp.simplify(anc[0]*tgt[1]-anc[1]*tgt[0])
    print("outcome",m,": ancilla prop. to P(%s alpha)psi:"%("+" if m==0 else "-"), ratio==0)
    if m==1:
        fixed=P(2*al)*anc; t2=P(al)*psi
        print("  after P(2alpha) correction prop. to P(alpha)psi:", sp.simplify(fixed[0]*t2[1]-fixed[1]*t2[0])==0)
# identity used in verification: P(a)XP(-a) = e^{-ia} P(2a) X
print("P(a)XP(-a) == e^{-ia}P(2a)X :", sp.simplify(P(al)*X*P(-al)-sp.exp(-sp.I*al)*P(2*al)*X)==sp.zeros(2))
