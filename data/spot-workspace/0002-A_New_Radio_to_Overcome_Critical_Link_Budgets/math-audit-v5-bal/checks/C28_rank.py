import numpy as np
rng=np.random.default_rng(0); bad=0
for T in range(1,9):
  for N in range(1,T+1):
    for _ in range(50):
      F=np.linalg.qr(rng.normal(size=(T,T))+1j*rng.normal(size=(T,T)))[0]
      x=np.exp(2j*np.pi*rng.random(N))
      D=np.zeros((N,T),complex); D[range(N),range(N)]=x
      if np.linalg.matrix_rank(D@F)!=N: bad+=1
print("rank failures",bad)
