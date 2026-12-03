import numpy as np
rng=np.random.default_rng(0)
for g in [1,2,3,4]:
    P=rng.normal(size=(g,2*g))+1j*rng.normal(size=(g,2*g))
    Q=np.block([[np.zeros((g,g)),np.eye(g)],[-np.eye(g),np.zeros((g,g))]])
    M=P@Q@P.conj().T
    for k in range(g):
        s=sum(P[k,i]*Q[i,j]*np.conj(P[k,j]) for i in range(2*g) for j in range(2*g))
        assert abs(s-M[k,k])<1e-10
    print(g,"ok; diag purely imaginary:",np.allclose(np.diag(M).real,0))
