# Witness that the hypotheses of Example 3.9 are satisfiable, and the (0,0,1/k) -> (0,0,0) step.
import cmath, math
S=lambda u: cmath.exp(-(1+u)/(1-u))          # singular inner fn, |S|=1 on circle minus {1}, no limit at 1
phi_inf=lambda u: S(u)-math.exp(-1)
phi=lambda k,u: S((1-1/(k+1))*u)-math.exp(-1)   # holomorphic past circle, phi_k(0)=0
print("phi_k(0):",[abs(phi(k,0)) for k in (1,5,50)])
print("sup|phi_k| on grid <=",max(abs(phi(k,r*cmath.exp(1j*t))) for k in (1,10,100,1000) for r in (0,.5,.9,.99,1) for t in [0.01*i for i in range(629)]))
for th in (0.5,0.1,0.02):
    u=cmath.exp(1j*th); print("theta",th,"|phi_k-phi_inf| k=1e2,1e4,1e6:",[abs(phi(k,u)-phi_inf(u)) for k in (10**2,10**4,10**6)])
print("boundary values of phi_inf near 1 oscillate:",[round(phi_inf(cmath.exp(1j*th)).real,3) for th in (0.01,0.009,0.008,0.007,0.006)])
print("dist((0,0,1/k),(0,0,0)) =",[1/k for k in (1,10,100)])
