import numpy as np
from scipy.stats import unitary_group
P=lambda a: np.diag([1,np.exp(1j*a)])
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
worst=0
for s in range(2000):
    U=unitary_group.rvs(2,random_state=s)
    V=U/np.sqrt(np.linalg.det(U))
    p,q=V[0,0],V[0,1]
    b=2*np.arccos(min(1,abs(p))); spc=-2*np.angle(p); smc=-2*np.angle(1j*q)
    a=(spc+smc)/2; c=(spc-smc)/2
    M=P(a)@H@P(b)@H@P(c)
    worst=max(worst,2-abs(np.trace(U.conj().T@M)))
print("C13 analytic ZXZ via P,H: worst 2-|tr(U^dag M)| over 2000 Haar U:",worst)
