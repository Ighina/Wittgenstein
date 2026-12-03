# Lemma 3.6 counterexample with k >= 0, gamma = 1, R = infinity.
# S = C, form dz (Example 2.9), metric ds^2 = lam(z)^2|dz|^2, lam = exp(-|z|^2) (smooth, Hermitian).
# ||dz||_h = 1/lam = exp(|z|^2) ; ||S||_{r,sup} = exp(r^2).
# harmonic measure on |z|=r is dtheta/2pi (conformal invariance; also = ||S|| dsigma/(2 pi r) by Lemma 2.12).
# k = exp(2|z|^2) > 0 smooth: k dV = dx dy.  E_k(r) = exp(2 r^2);  A_k(r) = int_{r0}^r pi t dt = pi (r^2-r0^2)/2.
import mpmath as mp
r0=mp.mpf(1)
for d in [mp.mpf('0.1'),mp.mpf(1),mp.mpf(3)]:
    bad=[]
    for r in [2,3,4,5,6,8,10,20]:
        r=mp.mpf(r)
        E=mp.e**(2*r**2); A=mp.pi*(r**2-r0**2)/2
        paper=mp.e**(r**2)*r**d*1*A**((1+d)**2)/(2*mp.pi)
        corrected=mp.e**(2*r**2)*r**d*A**((1+d)**2)/(2*mp.pi)   # ||S||^2_sup version
        bad.append((int(r), mp.nstr(E/paper,5), E<=corrected))
    print("delta=",d," (r, E_k/paper_bound, E_k<=||S||^2 bound):",bad)
print("log(E/paper_bound) ~ r^2 - poly(log r) -> infinity: Lemma 3.6 fails for ALL large r, a set of infinite gamma-measure.")
