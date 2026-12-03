import itertools, sympy as sp, numpy as np
x=sp.symbols('x',positive=True)
# C02
print("C02 limit log2(1+x)/(x/ln2) ->", sp.limit(sp.log(1+x,2)/(x/sp.log(2)),x,0,'+'))
# C01/C05 high-SNR: complex AWGN capacity vs rate-1/2 repetition
for s in [1e2,1e4,1e6]: print("C05 SNR",s,"log2(1+s)=",np.log2(1+s),"half-rep",0.5*np.log2(1+2*s))
# C03/C04 coherent combining gain (total power constraint / per-copy energy)
rng=np.random.default_rng(0)
for N in [1,2,8]:
    P=1.0; a=np.sqrt(P/N)*np.ones(N); sig=np.sum(a)**2; print("C03 N",N,"gain",sig/P)
    T=N; noise=rng.normal(size=(200000,T)); y=1+noise; z=y.sum(1)
    print("C04 T",T,"SNR gain", (T**2/np.var(z))/(1/1.0))
pre=lambda b,prev: [b[0]^prev]+[b[i]^b[i-1] for i in range(1,len(b))]
phi=lambda s: sp.pi/2 if s==0 else -sp.pi/2
# C06
for prev in [0,1]:
    d=pre([1]*148,prev); print("C06 prev",prev,"zeros",d.count(0))
for prev in [0,1]:
    d=pre([0]*148,prev); print("C06' all-zero prev",prev,"zeros",d.count(0))
# C08
for start in [0,1]:
    b=[(start+i)%2 for i in range(148)]
    for prev in [0,1]:
        d=pre(b,prev); print("C08 start",start,"prev",prev,"ones",d.count(1), "maxrun1", max(len(list(g)) for k,g in itertools.groupby(d) if k==1))
# C09: exhaustive small n
ok=True
for n in range(1,10):
    for b in itertools.product([0,1],repeat=n):
        for prev in [0,1]:
            alt=[i%2 for i in range(n)]
            bl=[bi^ai for bi,ai in zip(b,alt)]
            pl=prev^((-1)%2)  # alt bit preceding position 0 is 1
            d1=pre(bl,pl); d2=pre(list(b),prev)
            if [phi(s) for s in d1]!=[-phi(s) for s in d2]: ok=False
print("C09 exhaustive n<=9 phi(pre(b xor alt)) == -phi(pre(b)):",ok)
# C10/C11
print("C10", [sp.simplify(phi(s)-sp.pi/2) for s in [0,1]])
print("C11", [sp.simplify(sp.pi/2-phi(s)) for s in [0,1]])
print("C11 via -phi+pi/2", [sp.simplify(-phi(s)+sp.pi/2) for s in [0,1]])
# C07
for L in [5,6]: print("C07 window L",L,"steady symbols in run 147:",147-L+1)
# C12 continuous phase: shift +pi vs -pi with linear ramp
t=np.linspace(0,1,5); print("C12 phase traj +pi",np.pi*t,"-pi",-np.pi*t,"final exp equal",np.isclose(np.exp(1j*np.pi),np.exp(-1j*np.pi)))
