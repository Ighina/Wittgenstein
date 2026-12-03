# Checks Lemma 2.11/2.12 conventions in a planar model: S = small disc, L(z)=z+0.3z^2, o=0, Euclidean h.
import numpy as np, mpmath as mp
a=0.3
L=lambda z: z+a*z*z
Lp=lambda z: 1+2*a*z
Linv=lambda w: (-1+np.sqrt(1+4*a*w))/(2*a)
r=0.5
g=lambda z: (1/np.pi)*np.log(r/abs(L(z)))
th=np.linspace(0,2*np.pi,7,endpoint=False)
print("C12: gradient formula and direction at points of C(r)")
for t in th:
    z0=Linv(r*np.exp(1j*t)); h=1e-6
    d1=(abs(L(z0+h))-abs(L(z0-h)))/(2*h); d2=(abs(L(z0+1j*h))-abs(L(z0-1j*h)))/(2*h)
    phi=Lp(z0); Lb=np.conj(L(z0)); ratio=np.sqrt(Lb)/np.sqrt(L(z0))
    f1=(phi*ratio).real; f2=-(phi*ratio).imag
    n=np.array([d1,d2])/np.hypot(d1,d2); nz=n[0]+1j*n[1]
    # is n inward or outward? D(r)={|L|<r}
    eps=1e-4; out = abs(L(z0+eps*nz))>r
    # inward normal derivative of g along -n
    dg_in=(g(z0-eps*nz)-g(z0))/eps
    print(f"t={t:.2f} d1-f1={d1-f1:.1e} d2-f2={d2-f2:.1e} |grad|-|phi|={np.hypot(d1,d2)-abs(phi):.1e} n_points_outward={out} -1/2 dg/dn_inward={-0.5*dg_in:.4f} (paper wants +|phi|/(2pi r)={abs(phi)/(2*np.pi*r):.4f})")
print("Mean-value test: int u dpi with dpi=|phi|/(2 pi r) dsigma_E vs u(0)")
def integ(u):
    f=lambda t: (lambda z,dz: u(z)*abs(Lp(z))/(2*np.pi*r)*abs(dz))(Linv(r*np.exp(1j*t)), 1j*r*np.exp(1j*t)/Lp(Linv(r*np.exp(1j*t))))
    tt=np.linspace(0,2*np.pi,20001); vals=np.array([f(x) for x in tt]); return np.trapezoid(vals,tt)
for name,u in [("1",lambda z:1.0),("Re e^z",lambda z:np.exp(z).real),("Im(z^3+2z)",lambda z:(z**3+2*z).imag+5)]:
    print(name, integ(u), "u(0)=", u(0))
print("Sign version (inward, -1/2): total mass =", -integ(lambda z:1.0))
