import math
def L(eps):
    # iterated-log product, terminated once the iterate drops below 1 (any termination rule gives >=1 factors >=1 here)
    p=1.0; x=math.log2(1/eps)
    while x>=1:
        p*=x; x=math.log2(x) if x>1 else 0
    return p
for eps in [0.5,0.1,0.01,1e-3,1e-6,1e-12]:
    m=math.ceil(eps/L(eps))
    angles=[math.pi*l/2**m for l in range(1,2**m)]
    # worst-case distance of alpha in (0,2pi) to the grid
    worst=max(min(abs(a-g) for g in angles) for a in [k*2*math.pi/10000 for k in range(1,10000)])
    print(f"eps={eps:g} L={L(eps):.3f} m={m} grid={[round(a,4) for a in angles]} worst_gap={worst:.4f} > eps? {worst>eps}")
