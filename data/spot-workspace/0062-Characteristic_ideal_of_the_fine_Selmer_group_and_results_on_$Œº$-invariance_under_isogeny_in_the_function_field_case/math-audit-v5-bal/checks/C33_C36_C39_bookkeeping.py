# Bookkeeping checks for Thm 5.1 proof: additivity along exact sequences.
import sympy as sp
# C33: 0->k->S1->S2->c->0 ; dual 0->c^->S2^->S1^->k^->0, split via image I
mk, mc, mS1, mS2, mI = sp.symbols('mk mc mS1 mS2 mI')
sol = sp.solve([sp.Eq(mS2, mc+mI), sp.Eq(mS1, mI+mk)], [mI, mS1])
print("C33: mu(k^)-mu(c^) - (mu(S1^)-mu(S2^)) =", sp.simplify(mk-mc-(sol[mS1]-mS2)))
# C36: 0->k1->k2->k3->c1->c2->c3->0 ; log-chi alternating sum = 0
k1,k2,k3,c1,c2,c3 = sp.symbols('k1 k2 k3 c1 c2 c3')
rel = sp.Eq(k1-k2+k3-c1+c2-c3, 0)
lhs = sp.solve(rel, c1)[0] - k1          # log chi(c1)/chi(k1)
paper = (c2-k2)+(k3-c3)
print("C36: lhs - paper =", sp.simplify(lhs-paper))
# C39: 0->H0A->H0E1->H0E2->H1A->kerf2->0 ; coker f2 = H2A (H2E1=0)
h0A,h0E1,h0E2,h1A,h2A,kf2 = sp.symbols('h0A h0E1 h0E2 h1A h2A kf2')
kf2v = sp.solve(sp.Eq(h0A-h0E1+h0E2-h1A+kf2,0), kf2)[0]
correct = h2A - kf2v
paper11 = h2A + h0E1 + h0A - h1A - h0E2
print("C39: correct log ratio =", sp.expand(correct))
print("C39: paper (11) log ratio =", sp.expand(paper11))
print("C39: paper - correct =", sp.simplify(paper11-correct))
# concrete instance with orders (p=3): H0A=Z/p, H0E1=Z/p^2, H0E2=Z/p^3 via x->p^2 x, |H1A|=p^5
p=3
from itertools import product
ker=[x for x in range(p**2) if (p**2*x)%p**3==0]
img={(p**2*x)%p**3 for x in range(p**2)}
print("concrete: |ker H0E1->H0E2| =",len(ker)," |coker| =",p**3//len(img))
H1A=p**5; kerf2 = H1A//(p**3//len(img))
print("|ker f2| actual =",kerf2," correct formula:",H1A*p**2//(p*p**3)," paper-implied:",H1A*p**3//(p*p**2))
