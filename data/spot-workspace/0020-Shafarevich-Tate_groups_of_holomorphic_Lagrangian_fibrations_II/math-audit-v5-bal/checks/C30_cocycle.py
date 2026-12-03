# Lemma 3.0.2: additive Cech cocycle phi_ij (phi_ik = phi_ij + phi_jk), r*phi_ij = b_j - b_i,
# g_i = b_i / r (divisible group), phi'_ij = phi_ij + g_i - g_j. Check r*phi' = 0, phi' cocycle,
# phi' - phi a coboundary. Coefficients: Q^2 (divisible), random instances.
import random
from fractions import Fraction as F
random.seed(1)
bad=0
for trial in range(2000):
    n=random.randint(2,5); r=random.randint(1,6); d=2
    # build a cocycle phi with r*phi a coboundary: phi_ij = c_j - c_i + tors, tors_ij = (b_j-b_i)/r - (c_j - c_i)
    b=[[F(random.randint(-9,9)) for _ in range(d)] for _ in range(n)]
    phi={(i,j):[(b[j][k]-b[i][k])/r for k in range(d)] for i in range(n) for j in range(n)}
    # add an r-torsion-free perturbation that is itself a cocycle with r*.=coboundary: use another coboundary
    c=[[F(random.randint(-9,9),random.randint(1,5)) for _ in range(d)] for _ in range(n)]
    for (i,j) in phi: phi[(i,j)]=[phi[(i,j)][k]+c[j][k]-c[i][k] for k in range(d)]
    beta=[[r*c[i][k]+b[i][k] for k in range(d)] for i in range(n)]
    for (i,j) in phi:
        assert all(r*phi[(i,j)][k]==beta[j][k]-beta[i][k] for k in range(d))
    g=[[beta[i][k]/r for k in range(d)] for i in range(n)]
    new={(i,j):[phi[(i,j)][k]+g[i][k]-g[j][k] for k in range(d)] for (i,j) in phi}
    for i in range(n):
        for j in range(n):
            if any(r*x!=0 for x in new[(i,j)]): bad+=1
            for k in range(n):
                if any(new[(i,k)][t]!=new[(i,j)][t]+new[(j,k)][t] for t in range(d)): bad+=1
print("violations:",bad)
