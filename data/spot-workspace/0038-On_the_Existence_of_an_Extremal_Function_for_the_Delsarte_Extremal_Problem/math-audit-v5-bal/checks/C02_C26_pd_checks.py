# C02: |f(g)|<=f(0) for PD f via 2x2 Gram; C04/C26: int f >=0, ||f||_2^2 <= int|f| <= 2 int f_+ ;
# C27: convex combos stay PD with supp (.)_+ inside union of supports.
import numpy as np
rng=np.random.default_rng(0)
# PD example on R: autocorrelation of g = 1_[0,1]-1_[1,2] (has negative part), plus triangle
x=np.linspace(-6,6,24001); dx=x[1]-x[0]
def autocorr(gfun):
    t=np.linspace(-4,4,8001); dt=t[1]-t[0]; gv=gfun(t)
    c=np.correlate(gv,gv,mode='same')*dt
    return t,c
g1=lambda t: ((t>=0)&(t<1)).astype(float)-((t>=1)&(t<2)).astype(float)
g2=lambda t: ((t>=0)&(t<1)).astype(float)-0.5*((t>=1.5)&(t<2)).astype(float)
for name,gf in [('g1',g1),('g2',g2)]:
    t,c=autocorr(gf); dt=t[1]-t[0]; f=c/c[len(c)//2]
    Ip=np.sum(np.maximum(f,0))*dt; Im=np.sum(np.maximum(-f,0))*dt; I2=np.sum(f*f)*dt
    print(name,'f(0)=',f[len(f)//2],'max|f|=',np.abs(f).max(),'int f=',Ip-Im,'||f||2^2=',I2,'2int f+=',2*Ip, 'ok' , I2<=2*Ip+1e-9 and Ip-Im>=-1e-6)
    # Gram check at random points
    pts=rng.uniform(-3,3,6); idx=lambda s: int(round((s-t[0])/dt))
    M=np.array([[f[idx(a-b)] if abs(a-b)<4 else 0 for b in pts] for a in pts])
    print('  min eig Gram',np.linalg.eigvalsh((M+M.T)/2).min())
# C02 algebra: Hermitian PSD 2x2 [[a,b],[conj b,a]] => |b|<=a
worst=0
for _ in range(10000):
    A=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); H=A@A.conj().T
    # make Toeplitz-like: f(0) on diagonal must be equal; average diag
    a=np.real(H[0,0]+H[1,1])/2; b=H[0,1]
    if np.linalg.eigvalsh(np.array([[a,b],[np.conj(b),a]])).min()>=0: worst=max(worst,abs(b)-a)
print('C02 max(|b|-a) over PSD samples:',worst)
