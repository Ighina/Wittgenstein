# Lemma 3: from a d-dim rep phi (non-adjacent => orthogonal), psi(v)=phi(v) (x) conj(phi(v)) is a rep
# and c=(1/sqrt d) sum e_i(x)e_i gives |<c,psi(v)>|^2 = 1/d for every v, so theta <= d.
import numpy as np, itertools
rng=np.random.default_rng(0)
# C5 rep in dim 3 from clique cover of C5 = colouring of complement(C5)=C5 (3 cliques), random unitary
n=5; E={frozenset((i,(i+1)%5)) for i in range(5)}
col=[0,0,1,1,2]; d=3
U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
phi=[U@np.eye(d)[col[v]]*np.exp(1j*rng.uniform(0,6)) for v in range(n)]
assert all(abs(np.vdot(phi[a],phi[b]))<1e-12 for a,b in itertools.combinations(range(n),2) if frozenset((a,b)) not in E)
psi=[np.kron(p,p.conj()) for p in phi]
c=sum(np.kron(np.eye(d)[i],np.eye(d)[i]) for i in range(d))/np.sqrt(d)
print("psi rep ok:",all(abs(np.vdot(psi[a],psi[b]))<1e-12 for a,b in itertools.combinations(range(n),2) if frozenset((a,b)) not in E))
print("1/|<c,psi(v)>|^2:",[round(1/abs(np.vdot(c,q))**2,10) for q in psi]," => theta(C5)=sqrt5=%.4f <= xi(C5)<=3"%5**.5)
