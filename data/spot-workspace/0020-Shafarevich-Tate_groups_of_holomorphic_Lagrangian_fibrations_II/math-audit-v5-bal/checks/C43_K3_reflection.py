import numpy as np
# Lattice U+U+U+<-2>, basis e1,f1,e2,f2,e3,f3,c ; c^2=-2 (class of a smooth rational curve C)
G=np.zeros((7,7))
for i in range(3): G[2*i,2*i+1]=G[2*i+1,2*i]=1
G[6,6]=-2
q=lambda u,w:u@G@w
C=np.eye(7)[6]
s=lambda v: v + q(v,C)*C   # reflection v -> v - 2 q(v,C)/q(C,C) C = v + q(v,C) C
rng=np.random.default_rng(0)
# period sigma in C^perp with q(sigma)=0,q(sigma,sigmabar)>0: sigma = (e1+f1) + i(e2+f2)
sigma=np.array([1,1,0,0,0,0,0])+1j*np.array([0,0,1,1,0,0,0])
print('q(sigma)=',q(sigma,sigma),' q(sigma,sbar)=',q(sigma,sigma.conj()))
print('s_C(sigma)==sigma:',np.allclose(s(sigma),sigma))
print('s_C(C)=',s(C))
# orientation on a positive 3-plane: P=span(e1+f1,e2+f2,e3+f3) is fixed pointwise -> spinor norm +1, s_C in O^+
P=[np.array([1,1,0,0,0,0,0.]),np.array([0,0,1,1,0,0,0.]),np.array([0,0,0,0,1,1,0.])]
M=np.array([[q(s(p),pp) for pp in P] for p in P]); print('Gram of s_C(P) vs P:',M.tolist())
print('isometry:',all(abs(q(s(u),s(w))-q(u,w))<1e-12 for u in np.eye(7) for w in np.eye(7)))
