# C33: test T(r,R) >= -C r^2 / (4 ||S||_{r,inf}) on S = unit disc, S-form = dz,
# metric h = 2*lam/(1-|z|^2)^2 in the paper's conventions:
#   dV = sqrt(-1) h dz^dzbar = 2 h dx dy,  K = -(1/h) d^2 log h/dz dzbar = -(1/(4h)) Lap0 log h,
#   ||S||_h = |phi|/sqrt(h) (Lemma 2.12: coordinate with h(x0)=1 gives ||S|| = |phi|),
#   g_r = (1/pi) log(r/|z|),  (8): T = 1/2 int_{D(r)} g_r K dV - (same at r0).
import mpmath as mp
import sympy as sp
x,y,lam=sp.symbols('x y lam',positive=True)
h=2*lam/(1-x**2-y**2)**2
lap=sp.diff(sp.log(h),x,2)+sp.diff(sp.log(h),y,2)
K=sp.simplify(-lap/(4*h))
print("K =",K)          # expect -1/lam  => C = 1/lam
def T8(r,r0,lamv):
    # 1/2 int g K dV = 1/2 * (1/pi) * (-1/lam) * 2h * 2 pi s ds  integrated
    f=lambda s,R: 0.5*(1/mp.pi)*mp.log(R/s)*(-1/lamv)*2*(2*lamv/(1-s**2)**2)*2*mp.pi*s
    return mp.quad(lambda s:f(s,r),[0,r]) - mp.quad(lambda s:f(s,r0),[0,r0])
def Tdef(r,r0):
    return mp.log((1-r**2)/(1-r0**2))   # closed form of int dt/t int_{D(t)} R
r0,r=mp.mpf('0.1'),mp.mpf('0.5')
for lamv in [1,100,10**4,10**8]:
    lamv=mp.mpf(lamv); C=1/lamv
    Sinf=(1-r**2)/mp.sqrt(2*lamv)        # inf over |z|<r of ||dz||_h, alt normalisation /sqrt(lam) also tried
    Sinf2=(1-r**2)/mp.sqrt(lamv)
    T=T8(r,r0,lamv)
    paper=-C*r**2/(4*Sinf); paper2=-C*r**2/(4*Sinf2)
    corr=-C*r**2/(4*Sinf**2)
    print(f"lam={float(lamv):.0e} T(8)={float(T):.6f} Tdef={float(Tdef(r,r0)):.6f} "
          f"paper_bound={float(paper):.3e} (alt norm {float(paper2):.3e}) holds={T>=paper and T>=paper2} "
          f"| sq-bound={float(corr):.4f} holds={T>=corr}")
print("--- normalisation consistent with dV=2h dxdy (metric 2h|dz|^2): ||dz|| = 1/sqrt(2h) = (1-s^2)/(2 sqrt(lam))")
for lamv in [1,100,10**4,10**8]:
    lamv=mp.mpf(lamv); C=1/lamv
    Sinf=(1-r**2)/(2*mp.sqrt(lamv))
    T=T8(r,r0,lamv)
    paper=-C*r**2/(4*Sinf); corr=-C*r**2/(4*Sinf**2)
    print(f"lam={float(lamv):.0e} T={float(T):.6f} paper -Cr^2/(4||S||_inf)={float(paper):.3e} holds={T>=paper} | -Cr^2/(4||S||_inf^2)={float(corr):.4f} holds={T>=corr}")
print("scale check: T(r,R) independent of lam; paper bound ~ lam^(-1/2) -> 0, so for large lam it fails for ANY fixed normalisation constant of ||S||")
