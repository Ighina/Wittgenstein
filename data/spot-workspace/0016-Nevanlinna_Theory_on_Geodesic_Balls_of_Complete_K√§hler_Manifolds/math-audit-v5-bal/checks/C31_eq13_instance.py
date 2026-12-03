# (13) in the planar model S=C, form dz, metric with h = exp(-2|z|^2)/2 (so ||dz||_{r,sup} = exp(r^2) up to a constant),
# f = exp(z), a_j = 0, 1, -1 (q=3).  xi = f^*Phi / ((i/pi) h dz^dzbar) => log xi = log xi_eucl - log h = log xi_eucl + 2|z|^2 + const.
# Claim (13): mean_{|z|=r} log xi <= (1+d)^2 log T(r) + log||S||_{r,sup} + (2+d) log gamma + d log r + O(1), gamma = 1.
# T_f(r) = r/pi + O(1) for exp (Ahlfors-Shimizu), metric-independent.
import numpy as np
def chord2(w,a):  # ||w,a||^2
    return np.abs(w-a)**2/((1+abs(a)**2)*(1+np.abs(w)**2))
def mean_log_xi_eucl(r,M=2_000_000):
    th=(np.arange(M)+0.5)*2*np.pi/M; z=r*np.exp(1j*th); w=np.exp(z)
    val=np.log(np.abs(w)**2/(1+np.abs(w)**2)**2)  # log |f'|^2/(1+|f|^2)^2 , f'=f
    for a in (0,1,-1):
        c=chord2(w,a); c=np.clip(c,1e-300,1-1e-15)
        val-=np.log(c)+2*np.log(np.log(1/c))
    return val.mean()
d=0.5
for r in [5.3,8.3,12.3,16.3,20.3]:
    L=mean_log_xi_eucl(r)+2*r**2          # LHS up to an additive constant
    R=(1+d)**2*np.log(r/np.pi)+r**2+d*np.log(r)   # RHS up to O(1)
    print("r=%5.1f  LHS-RHS = %10.2f   (r^2 = %.1f)"%(r,L-R,r**2))
print("LHS-RHS grows like r^2: (13) with coefficient 1 on log||S||_sup fails; coefficient 2 (from the corrected co-area) would give LHS-RHS = O(r) - ... see evidence")
