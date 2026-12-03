# C13: intermediate display |Q(x)| > |A_j|/|x-a_j| * q/(2q-1) on E_vj ; final |Q|>rho/(2|x-a_j|)
# C15: outside all E_vi: log+|Q| >= sum log+ 1/|x-a_i| - q log+(2k/d) - log(2/rho)   (archimedean, n_v=1)
import numpy as np, math, itertools
rng=np.random.default_rng(1)
def data(a):
    q=len(a); A=np.array([1/np.prod([a[j]-a[i] for i in range(q) if i!=j]) for j in range(q)])
    rho=abs(A).min(); sig=abs(A).max(); d=min(abs(a[i]-a[j]) for i in range(q) for j in range(i+1,q))
    k=0.5+(q-1)*sig/rho; return A,rho,sig,d,k
lp=lambda r: max(0.0, math.log(r))
c13_mid=c13_fin=0; c15=0; worst15=None; ex13=None
for trial in range(4000):
    q=int(rng.integers(2,6)); scale=10**rng.uniform(-3,2)
    a=list((rng.normal(size=q)+1j*rng.normal(size=q)*rng.integers(0,2))*scale)
    A,rho,sig,d,k=data(a)
    for _ in range(60):
        j=int(rng.integers(q)); r=d/(2*k)*rng.uniform(0,1)**0.5; x=a[j]+r*np.exp(1j*rng.uniform(0,2*np.pi))
        Q=1/np.prod([x-ai for ai in a]); t=abs(x-a[j])
        if not abs(Q)> abs(A[j])/t*q/(2*q-1): c13_mid+=1; ex13=ex13 or (a,j,x,abs(Q),abs(A[j])/t*q/(2*q-1))
        if not abs(Q)> rho/(2*t): c13_fin+=1
        # outside points
        x=a[j]+ (d/(2*k))*10**rng.uniform(0,2)*np.exp(1j*rng.uniform(0,2*np.pi))
        if min(abs(x-ai) for ai in a) < d/(2*k): continue
        Q=1/np.prod([x-ai for ai in a])
        rhs=sum(lp(1/abs(x-ai)) for ai in a)-q*lp(2*k/d)-math.log(2/rho)
        gap=lp(abs(Q))-rhs
        if worst15 is None or gap<worst15[0]: worst15=(gap,q,a,x,rho)
        if gap<-1e-9: c15+=1
print("C13 intermediate failures:",c13_mid," final failures:",c13_fin)
print("C13 example:",ex13)
print("C15 outside-E failures:",c15," min gap:",worst15[0], "q,rho:",worst15[1],worst15[4])
# explicit-constant check of m(Q,inf) >= sum m(x,a_j) - C_S over Q, S={inf}, chordal m as defined l.37
a=[0.0,10.0]; A,rho,sig,d,k=data(a); q=2
CS=q*lp(2*k/d)+math.log(2/rho)
for t in [1e-2,1e-4,1e-6]:
    x=10+t; Q=1/(x*(x-10))
    mQ=math.log(math.sqrt(1+Q*Q))
    m=sum(math.log(math.sqrt(1+x*x)*math.sqrt(1+aj*aj)/abs(x-aj)) for aj in a)
    print(f"t={t}: m(Q,inf)={mQ:.4f}  sum m(x,a_j)-C_S={m-CS:.4f}  holds={mQ>=m-CS}")
