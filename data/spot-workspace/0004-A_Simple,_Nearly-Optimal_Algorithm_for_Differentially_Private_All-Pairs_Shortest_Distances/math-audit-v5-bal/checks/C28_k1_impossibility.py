import math
# k=1: claimed additive term C*k*n^{1/k}*log^{2.5} n*log(k)*log(1/g)/eps = 0 since log 1 = 0.
# Path graph, all weights eta < 1/(alpha-1); neighbour G' raises one edge (u,v) by 1.
# Accuracy with beta=0: out(u,v) in [eta, alpha*eta] under G, in [1+eta, alpha(1+eta)] under G'. Disjoint.
# DP needs P_G[A] <= e^eps P_G'[A] + delta with P_G[A]>=1-g, P_G'[A]<=g.
for n in (16, 10**6):
  alpha=10*math.log(math.log(n)) if n>16 else 10.0
  eta=0.5/alpha
  assert alpha*eta < 1+eta
  for eps,g,delta in [(1,0.1,0),(1,0.1,0.01),(1,0.25,0.01),(0.5,0.5,0.0)]:
    lhs=1-g; rhs=math.exp(eps)*g+delta
    print(f"n={n} alpha={alpha:.2f} eps={eps} gamma={g} delta={delta}: need {lhs:.3f} <= {rhs:.3f}? {lhs<=rhs}")
