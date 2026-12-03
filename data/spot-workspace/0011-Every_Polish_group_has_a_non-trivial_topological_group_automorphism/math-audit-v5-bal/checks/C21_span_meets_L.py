# Cantor group G = Z_2^omega, L = span{e0,e1,e2}. K = {v : v_0..v_5 = 0} (clopen subgroup, K cap L = 0).
# U = A + K, A subset of Z_2^6 (first 6 coords), tails (coords 3,4,5) bijective onto Z_2^3.
# Check: (1) a != a' in A => a+a' not in L  (=> (x+U) cap (x'+U) empty for distinct x,x' in L)
#        (2) L + A = Z_2^6 (=> L + U = G, F_L empty, U is a maximal element of P)
#        (3) span(A) = Z_2^6  (=> span(U) = G, so span(Y) = G contains L)
import itertools
def vec(bits): return tuple(bits)
def add(a,b): return tuple((x+y)%2 for x,y in zip(a,b))
heads = {(1,0,0):(0,0,0),(0,1,0):(0,0,0),(0,0,1):(0,0,0),(0,0,0):(0,0,0),
         (1,1,0):(1,0,0),(1,0,1):(0,1,0),(0,1,1):(0,0,1),(1,1,1):(0,0,0)}
A=[h+t for t,h in heads.items()]
L={h+(0,0,0) for h in itertools.product((0,1),repeat=3)}
zero=(0,)*6
assert zero in A
c1=all(add(a,b) not in L for a in A for b in A if a!=b)
c2=len({add(l,a) for l in L for a in A})==64
span={zero}
for a in A: span|={add(s,a) for s in span}
c3=len(span)==64
print("pairwise sums avoid L-{0}:",c1); print("L+A = Z_2^6 (U maximal, F_L empty):",c2)
print("span(A) = Z_2^6 (so span(U)=G contains L):",c3, "| L subset span(A):", L<=span)
