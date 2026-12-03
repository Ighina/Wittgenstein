import numpy as np
rng=np.random.default_rng(0)
for N,T in [(1,1),(2,2),(2,5),(4,4),(3,7)]:
    h=rng.normal(size=N)+1j*rng.normal(size=N)
    x=np.exp(2j*np.pi*rng.random(N))
    D=np.zeros((N,T),complex); D[range(N),range(N)]=x
    F=np.linalg.qr(rng.normal(size=(T,T))+1j*rng.normal(size=(T,T)))[0]
    lhs=h@D@F; rhs=sum(h[n]*x[n]*F[n] for n in range(N))
    mf=np.array([lhs@F[m].conj() for m in range(N)])
    # DFT constant envelope
    Fd=np.exp(2j*np.pi*np.outer(np.arange(T),np.arange(T))/T)
    env=np.abs(D@Fd)[:N]
    # rank of phi x
    phi=rng.normal(size=(N,1))+1j*rng.normal(size=(N,1))
    r=np.linalg.matrix_rank(phi@x.reshape(1,N))
    print(N,T,"eq4 err",np.abs(lhs-rhs).max(),"MF crosstalk err",np.abs(mf-h*x).max(),"env range",env.min(),env.max(),"rank",r)
