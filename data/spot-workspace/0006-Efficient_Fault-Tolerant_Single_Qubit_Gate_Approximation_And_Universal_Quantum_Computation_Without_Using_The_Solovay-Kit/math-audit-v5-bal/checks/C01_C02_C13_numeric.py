import numpy as np, mpmath as mp, sympy as sp
# C01
d=sp.symbols('d',real=True)
expr=sp.sqrt((1-sp.cos(d))**2+sp.sin(d)**2)
print("C01 simplify:",sp.simplify(sp.trigsimp(((1-sp.cos(d))**2+sp.sin(d)**2)-4*sp.sin(d/2)**2)))
P=lambda a: np.diag([1,np.exp(1j*a)])
worst=-1
rng=np.random.default_rng(0)
for _ in range(20000):
    a,D=rng.uniform(-10,10,2)
    n=np.linalg.norm(P(a)-P(a+D),2); f=np.sqrt((1-np.cos(D))**2+np.sin(D)**2)
    assert abs(n-f)<1e-12
    worst=max(worst,n-abs(D))
print("C01 max(norm-|D|) over 20000 samples:",worst)
# C02
mp.mp.dps=30
print("C02 log_phi 2 =",mp.log(2)/mp.log((1+mp.sqrt(5))/2))
# C13: U ~ P(a) H P(b) H P(c)
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
from scipy.stats import unitary_group
from scipy.optimize import least_squares
def res(x,U):
    a,b,c=x; M=P(a)@H@P(b)@H@P(c)
    # compare up to phase: |tr(U^dag M)|=2
    return [2-abs(np.trace(U.conj().T@M))]
bad=0
for s in range(200):
    U=unitary_group.rvs(2,random_state=s)
    best=min((least_squares(res,rng.uniform(0,2*np.pi,3),args=(U,)).cost for _ in range(5)))
    if best>1e-12: bad+=1
print("C13 failures out of 200 random U(2):",bad)
