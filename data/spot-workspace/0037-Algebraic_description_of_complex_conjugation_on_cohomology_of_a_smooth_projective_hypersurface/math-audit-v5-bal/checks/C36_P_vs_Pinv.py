# n=1 (m=0), e=3: X = 3 points in P^1. H_0(X,Z)_0 = {sum-zero 0-cycles}, basis g1=p1-p2, g2=p2-p3.
import numpy as np, sympy as sp
P=sp.Matrix([[2,-1],[-1,2]])   # intersection matrix of points: p_i.p_j = delta_ij
print("P =",P.tolist(),"det =",P.det(), "(= e = 3, consistent with C35)")
gam=[sp.Matrix([1,-1,0]),sp.Matrix([0,1,-1])]
assert all((gam[a].T*gam[b])[0]==P[a,b] for a in range(2) for b in range(2))
rng=np.random.default_rng(0)
for trial in range(3):
    # primitive class omega on 3 points: values with sum 0 (complex)
    v=[sp.Rational(int(rng.integers(-5,6)))+sp.I*int(rng.integers(-5,6)) for _ in range(2)]
    w=sp.Matrix([v[0],v[1],-v[0]-v[1]])
    true=sum(w[k]*sp.conjugate(w[k]) for k in range(3))      # int_X omega ^ conj(omega)
    p=sp.Matrix([ (g.T*w)[0] for g in gam])                   # periods int_{gamma_i} omega
    pc=p.applyfunc(sp.conjugate)
    paper=sp.expand((p.T*P*pc)[0])                            # U_{k,gamma} per l.515 (P)
    dual=sp.expand((p.T*P.inv()*pc)[0])                       # correct dual-basis formula
    print(f"omega={list(w)}: int omega^conj(omega)={sp.expand(true)}, paper p^T P pbar={paper}, p^T P^-1 pbar={dual}")
# deterministic example
w=sp.Matrix([1,-1,0]); p=sp.Matrix([(g.T*w)[0] for g in gam])
print("omega=(1,-1,0): true=",(w.T*w)[0]," paper=",(p.T*P*p)[0]," P^-1 version=",(p.T*P.inv()*p)[0])
print("Even case check: Q^{-T} == Q ?", (lambda Q: Q.inv().T==Q)(sp.Matrix([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]])))
print("Odd case: P^{-T}==P possible only if det P = +-1; here det P = ", P.det())
