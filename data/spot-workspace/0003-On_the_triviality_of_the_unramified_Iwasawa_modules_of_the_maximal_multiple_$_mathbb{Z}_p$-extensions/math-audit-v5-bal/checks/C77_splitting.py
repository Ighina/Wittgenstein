# C77: the module Gal(C/N) = X_G (+) Z_p^2 with tau acting trivially on X_G and on the quotient
# Gal(k~/N) (Gal(k~/k_cyc) abelian), i.e. tau = [[I, V],[0, I]].  Claim of l.1093: adding linear
# forms of g_1..g_{m-2} to g_{m-1}, g_m gives a tau-stable complement H.  Search mod p (F_p model).
import itertools
import numpy as np
p=3
def span(vecs):
    S=set()
    for co in itertools.product(range(p),repeat=len(vecs)):
        S.add(tuple(sum(c*np.array(v) for c,v in zip(co,vecs))%p))
    return S
# m=3: basis g1 (X_G, rank 1), g2,g3 (lifts of Gal(k~/N) ~ Z_p^2)
for V in [(0,0),(1,0),(1,2)]:
    T=np.array([[1,V[0],V[1]],[0,1,0],[0,0,1]])  # columns = tau(g_j)
    XG=span([(1,0,0)])
    found=0
    for w1,w2 in itertools.product(range(p),repeat=2):   # H = <g2+w1 g1, g3+w2 g1>  (all complements)
        h1=(w1,1,0); h2=(w2,0,1); H=span([h1,h2])
        if all(tuple(T.dot(np.array(h))%p) in H for h in [h1,h2]): found+=1
    print("V=",V,"tau-stable complements:",found)
