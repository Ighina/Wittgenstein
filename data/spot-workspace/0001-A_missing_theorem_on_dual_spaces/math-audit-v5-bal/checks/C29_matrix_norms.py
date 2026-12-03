# C28/C29: for complex scalar matrices A (entries phi_ij(x_kl)),
# (a) ||Re A|| <= ||A||  (l.160), (b) A = Re A - i Re(iA) entrywise identity phi(x)=Re phi(x) - i Re phi(ix),
# (c) ||A|| <= ||Re A|| + ||Re(iA)|| <= 2 max  (l.165)
import numpy as np
rng=np.random.default_rng(0); op=lambda M: np.linalg.norm(M,2)
worst_a=worst_c=0; maxid=0; ratio=0
for _ in range(20000):
    m,n=rng.integers(1,5,2)
    A=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
    worst_a=max(worst_a, op(A.real)-op(A))
    maxid=max(maxid, np.abs(A-(A.real-1j*(1j*A).real)).max())
    worst_c=max(worst_c, op(A)-op(A.real)-op((1j*A).real))
    ratio=max(ratio, op(A)/max(op(A.real),op((1j*A).real)))
print("max(||ReA||-||A||) =",worst_a)
print("max identity residual =",maxid)
print("max(||A||-||ReA||-||Re iA||) =",worst_c)
print("max ||A||/max(||ReA||,||Re iA||) =",ratio," (<=2 required)")
# scalar identity phi(x) = Re phi(x) - i Re phi(i x) for C-linear phi(x)=c*x
for c in [1+2j,-3j,0.5]:
    for x in [1,1j,2-1j]:
        phi=lambda z:c*z
        assert abs(phi(x)-(phi(x).real-1j*phi(1j*x).real))<1e-12
print("scalar identity OK")
