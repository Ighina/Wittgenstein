import math
def L(eps):
    p=1.0; x=math.log2(1/eps)
    while x>=1:
        p*=x; x=math.log2(x) if x>1 else 0
    return p
for eps in [0.5,0.1,1e-2,1e-4,1e-8,1e-16]:
    print(f"eps={eps:g}  eps*L={eps*L(eps):.3e}  (claimed gate count O(eps*L), <1 means fewer than one gate)   angle accuracy eps*L={eps*L(eps):.3e} vs eps={eps:g} coarser? {eps*L(eps)>eps}   delta<=eps/ceil(log2(1/eps))={eps/math.ceil(math.log2(1/eps)):.3e}")
