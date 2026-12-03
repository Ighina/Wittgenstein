# Toy model of the trivialising case (C47) and of the degree bookkeeping (C46):
# G = free (pro-)group on k generators acting TRIVIALLY on finite modules
# 0 -> A -> B -> C -> 0 with B = Z/l^2, A = lB = Z/l, C = B/A = Z/l (phi = projection).
# For a free group: H^0(M)=M, H^1(M)=Hom(F_k,M)=M^k (cocycles = arbitrary images of generators,
# coboundaries = 0 for trivial action), H^2 = 0.
# g2 : H^1(B) -> H^1(C).  Paper (C47) says ker(g2)=H^0(A), coker(g2)=H^1(A).
import itertools
for l in (2, 3, 5):
    for k in (1, 2, 3):
        B = range(l*l)
        proj = lambda b: b % l           # B -> C, kernel = l*B = A
        H1B = list(itertools.product(B, repeat=k))
        imgs = {tuple(proj(x) for x in f) for f in H1B}
        ker = sum(1 for f in H1B if all(proj(x) == 0 for x in f))
        coker = l**k // len(imgs)
        print(f"l={l} k={k}: |ker g2|={ker}  |H^0(A)|={l}  |H^1(A)|={l**k}  |coker g2|={coker}  |H^2(A)|=1")
