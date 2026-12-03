"""Rational model of Gal(k~/k) (x) Q_p for a quartic CM field k, p split completely.
Coordinates: for each prime v_i = (sigma^i P) cap k, i=0..3 (p,q,pbar,qbar), the local group
k_v^x (x) Q_p = Q_p^2 = (val, log).  Gal(k~/k)(x)Q = Q_p^8 / W, W = span of S-units
(eps, alpha, alpha-bar, beta, beta-bar), (alpha)=p^h, (beta)=q^h.
sigma|_k of Lemma 3.1.2 is the cyclic shift S of the four local factors (pi_Q o sigma o pi_P^{-1}
identifies k_p = Q_p = k_q).  It exists iff S(W) = W.  Lemma 3.1.3's parametrisation exists iff
M.N = 0 (derived by hand; checked here numerically)."""
import sympy as sp
def model(u,P0,M0,M1,N0,N1,n,h=1):
    P1=-P0  # Iwasawa log of N_{k/Q}(alpha)=+-p^h is 0
    def vec(val,log):
        v=[0]*8
        for i in range(4): v[2*i]=val[i]; v[2*i+1]=log[i]
        return sp.Matrix(v)
    Lal=[(P0+M0)/2,(P1+M1)/2,(P0-M0)/2,(P1-M1)/2]
    Q0,Q1=P1+n*u,P0-n*u
    Lbe=[(Q0+N0)/2,(Q1+N1)/2,(Q0-N0)/2,(Q1-N1)/2]
    sh2=lambda L:[L[2],L[3],L[0],L[1]]
    W=sp.Matrix.hstack(vec([0]*4,[u,-u,u,-u]),vec([h,0,0,0],Lal),vec([0,0,h,0],sh2(Lal)),
                       vec([0,h,0,0],Lbe),vec([0,0,0,h],sh2(Lbe)))
    S=sp.zeros(8)
    for i in range(4):
        j=(i+1)%4; S[2*j,2*i]=1; S[2*j+1,2*i+1]=1
    descends = sp.Matrix.hstack(W,S*W).rank()==W.rank()
    return descends, sp.nsimplify(M0*N0+M1*N1)
R=sp.Rational
print("cyclic-type (N=(-M1,M0)):", model(R(3),R(5),R(7),R(11),-R(11),R(7),R(2)))
print("generic D8-type        :", model(R(3),R(5),R(7),R(11),R(13),R(17),R(2)))
print("D8 with M.N=0 but N!=(-M1,M0):", model(R(3),R(5),R(7),R(11),-R(22),R(14),R(2)))
