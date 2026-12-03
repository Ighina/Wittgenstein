# Counterexample to Theorem 4.1/II read with an UNnormalized omega (int omega = c != 1).
# S = C (dz-exhausted, ||dz||=1, flat => T(r,R)=0), target P^1 (g=0), f = e^z,
# a = 0, inf, 1 (q=3). omega = c*omega_FS  => T_{f,omega} = c*T_FS(r) + O(1).
# Classical: T_FS(r, e^z) = r/pi + O(1); Nbar(r,0)=Nbar(r,inf)=0; Nbar(r,1) = N(r,1) (simple zeros at 2 pi i k).
import mpmath as mp
def T(r):  # Nevanlinna char of e^z: m(r,inf) = (1/2pi) int log^+ |e^{r e^{it}}| = r/pi
    return mp.quad(lambda t: max(r*mp.cos(t),0), [0, 2*mp.pi])/(2*mp.pi)
def N1(r, r0=1.0):  # zeros of e^z-1 at 2 pi i k, k in Z
    # n(t) = #{k: 2 pi |k| < t}; N(r) = int_{r0}^r n(t)/t dt (k=0 is inside r0 disc => counted with weight)
    def n(t): return 2*mp.floor(t/(2*mp.pi) - 1e-15) + 1
    pts = [r0] + [2*mp.pi*k for k in range(1, int(r/(2*mp.pi))+1) if 2*mp.pi*k > r0] + [r]
    return sum(mp.quad(lambda t: n(t)/t, [pts[i], pts[i+1]]) for i in range(len(pts)-1))
for c in [1, 2, 10]:
    for r in [100, 1000, 10000]:
        lhs = (3-2+0)*c*T(r); rhs = N1(r)
        print(f"c={c} r={r}: (q-2)T_omega={float(lhs):.1f}  sum Nbar={float(rhs):.1f}  gap={float(lhs-rhs):.1f}  log T={float(mp.log(c*T(r))):.2f}")
