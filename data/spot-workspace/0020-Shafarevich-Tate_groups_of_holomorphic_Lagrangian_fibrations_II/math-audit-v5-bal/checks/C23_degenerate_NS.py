# K3 lattice Lambda = U^3 + E8(-1)^2, eta = e1 (isotropic) in first U.
# Non-algebraic elliptic K3: NS_Q = Q*eta. p: H^2(Q) -> H^{0,2} has kernel NS_Q (paper's claim).
# Q-dim of p(V) = dim V - dim(V cap NS_Q).
import sympy as sp
U = sp.Matrix([[0,1],[1,0]])
E8 = sp.Matrix([[2,-1,0,0,0,0,0,0],[-1,2,-1,0,0,0,0,0],[0,-1,2,-1,0,0,0,-1],[0,0,-1,2,-1,0,0,0],
                [0,0,0,-1,2,-1,0,0],[0,0,0,0,-1,2,-1,0],[0,0,0,0,0,-1,2,0],[0,0,-1,0,0,0,0,2]])
G = sp.diag(U,U,U,-E8,-E8)
assert G.shape==(22,22) and G.det()!=0
eta = sp.zeros(22,1); eta[0]=1
print("q(eta)=", (eta.T*G*eta)[0])
NS = eta                                   # basis of NS_Q
T = (NS.T*G).nullspace()                   # T_Q = NS^perp
Tm = sp.Matrix.hstack(*T)
print("dim T_Q =", Tm.shape[1], " dim(NS+T) =", sp.Matrix.hstack(NS,Tm).rank(), "of 22")
# W_Q = classes restricting trivially to fibre = eta^perp (kernel of x -> q(x,eta)); here = T_Q
W = Tm
def pdim(V):  # dim p(V) = rank(V) - dim(V cap NS)
    return sp.Matrix.hstack(V,NS).rank() - NS.rank() if True else None
I = sp.eye(22)
print("Q-dim p(H^2(Q)) =", sp.Matrix.hstack(I,NS).rank()-NS.rank())
print("Q-dim p(T_Q)=p(W_Q) =", sp.Matrix.hstack(W,NS).rank()-NS.rank())
