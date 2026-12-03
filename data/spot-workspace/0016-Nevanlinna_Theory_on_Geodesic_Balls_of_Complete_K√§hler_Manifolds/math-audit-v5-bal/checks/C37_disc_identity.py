# C37: f(z)=z on the unit disc (dz-exhausted, R=1, Example 2.10), a=0.
# T_f(r) = int_{r0}^r dt/t int_{D(t)} f^*omega_FS, omega_FS = dd^c log(1+|z|^2), dd^c = (i/2pi) d dbar
#   f^*omega_FS = (1/pi) dxdy/(1+|z|^2)^2 ; int_{D(t)} = t^2/(1+t^2)
# Nbar(r,0) = int_{r0}^r n(t,0)/t dt = log(r/r0)   (simple zero at 0)
import mpmath as mp
def T(r,r0): return mp.quad(lambda t: (1/t)*mp.quad(lambda s: (1/mp.pi)*2*mp.pi*s/(1+s**2)**2,[0,t]),[r0,r])
def Nb(r,r0): return mp.log(r/r0)
for r0 in [mp.mpf('0.5'),mp.mpf('0.1')]:
    for r in [mp.mpf('0.9'),mp.mpf('0.999'),mp.mpf('0.999999')]:
        print(f"r0={float(r0)} r={float(r)} T={float(T(r,r0)):.6f} closed={float(0.5*mp.log((1+r**2)/(1+r0**2))):.6f} Nbar={float(Nb(r,r0)):.6f} ratio={float(Nb(r,r0)/T(r,r0)):.4f}")
    lim=mp.log(1/r0)/(0.5*mp.log(2/(1+r0**2)))
    print(f"  limsup Nbar/T = {float(lim):.4f}  => simple defect delta_bar_f(0) = {float(1-lim):.4f}  (< 0)")
# FMT sanity: T = m + N - m(r0), m(r,0) = log(sqrt(1+r^2)/r)
r0,r=mp.mpf('0.5'),mp.mpf('0.8')
m=lambda r: mp.log(mp.sqrt(1+r**2)/r)
print("FMT residual:", float(T(r,r0)-(m(r)+Nb(r,r0)-m(r0))))
