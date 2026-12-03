# lb_T(A) = (4piA - kT A^2)/(4piA - A^2) vs f_T(A) = 1/(1 + e^{-B(A)T} E(A))
import mpmath as mp
mp.mp.dps=60
def B(A): return (A**2+(4*mp.pi-A)**2)/(A*(4*mp.pi-A))
def E(A,k0): return (k0-1)*A**2/(4*mp.pi*A-k0*A**2)
def lb(A,k): return (4*mp.pi*A-k*A**2)/(4*mp.pi*A-A**2)
def fT(A,k0,T): return 1/(1+mp.e**(-B(A)*T)*E(A,k0))
for (k0,kT,T) in [(2,2,1),(2,1.5,0.1),(1.1,1.05,0.01),(3,1.0001,2)]:
    amax=min(4*mp.pi/k0,4*mp.pi/kT)
    worst=None
    for i in range(1,2000):
        A=amax*mp.mpf(i)/2000
        d=lb(A,kT)-fT(A,k0,T)
        if d>=0: worst=A
    print(f"k0={k0} kT={kT} T={T}: A in grid with lb>=f_T: {worst}")
    for A in [mp.mpf('1e-1'),mp.mpf('1e-2'),mp.mpf('1e-3')]:
        print("   A=",A," lb-f_T=",mp.nstr(lb(A,kT)-fT(A,k0,T),8),"  1-lb=",mp.nstr(1-lb(A,kT),8)," 1-f_T=",mp.nstr(1-fT(A,k0,T),8))
