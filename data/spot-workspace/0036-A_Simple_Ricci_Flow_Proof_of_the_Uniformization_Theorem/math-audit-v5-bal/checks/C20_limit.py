import mpmath as mp
mp.mp.dps=60
pi=mp.pi
def B(A): return (A**2+(4*pi-A)**2)/(A*(4*pi-A))
k0,kT,T=mp.mpf(3),mp.mpf(2),mp.mpf('0.1')   # sample: kT-1=1 > (k0-1)e^{-2T}=2e^{-0.2}=1.637? no -> pick kT so hypothesis holds
kT=mp.mpf('2.8'); print("hyp kT-1 > (k0-1)e^{-2T}:", kT-1 > (k0-1)*mp.e**(-2*T))
print(" A        e^{-B T}*ratio(3.3 LHS)   RHS (kT-1)/(k0-1)   LB(2.4 at T)       f(T)=1/(1+e^{-BT-C})   LB>=f (l.93)?")
for A in [mp.mpf(x) for x in ['1','0.5','0.1','0.05','0.01','0.001']]:
    ratio=(4*pi*A-kT*A**2)/(4*pi*A-k0*A**2)
    lhs=mp.e**(-B(A)*T)*ratio
    E=(k0-1)*A**2/(4*pi*A-k0*A**2)
    f=1/(1+mp.e**(-B(A)*T)*E)
    LB=(4*pi*A-kT*A**2)/(4*pi*A-A**2)
    print(mp.nstr(A,4), mp.nstr(lhs,6), mp.nstr((kT-1)/(k0-1),6), mp.nstr(1-LB,6),"(1-LB)", mp.nstr(1-f,6),"(1-f)", LB>=f)
