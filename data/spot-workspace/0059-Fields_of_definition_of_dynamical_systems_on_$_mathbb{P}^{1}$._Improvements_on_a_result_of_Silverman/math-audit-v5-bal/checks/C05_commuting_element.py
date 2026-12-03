# C04/C05: which of tau*f^-1, f^-1*tau commutes with phi, given tau phi tau^-1 = f phi f^-1 ?
# Part A: abstract group search in S_4.  Part B: concrete semilinear example over k=R, K=C.
import itertools, random
from sympy.combinatorics import Permutation
from sympy import I, symbols, conjugate, simplify, expand, Rational
G = [Permutation(list(p)) for p in itertools.permutations(range(4))]
# C04: f commutes with phi => tau phi tau^-1 == (tau f^-1) phi (tau f^-1)^-1
bad4 = 0
for phi in G:
    for f in G:
        if f*phi != phi*f: continue
        for tau in G:
            g = tau*(~f)  # sympy Permutation product order irrelevant for identity check; use group law consistently
            if tau*phi*(~tau) != g*phi*(~g): bad4 += 1
print("C04 identity failures in S4:", bad4)
# C05: tau phi tau^-1 == f phi f^-1  =>  does tau f^-1 commute? does f^-1 tau commute?
n=0; fail_tf=0; fail_ft=0; ex=None
for phi in G:
    for f in G:
        for tau in G:
            if tau*phi*(~tau) != f*phi*(~f): continue
            n+=1
            a = tau*(~f); b=(~f)*tau
            if a*phi != phi*a:
                fail_tf+=1; ex = ex or (phi,f,tau)
            if b*phi != phi*b: fail_ft+=1
print("C05 instances:",n," tau*f^-1 fails to commute:",fail_tf," f^-1*tau fails:",fail_ft)
print("witness (phi,f,tau):",ex)
# Part B: K=C, sigma = complex conjugation, tau(z)=conj(z); psi(z)=z^2 real; h(z)=z+i; phi = h psi h^-1
z = symbols('z')
psi = lambda w: w**2
phi = lambda w: psi(w - I) + I
phis = lambda w: psi(w + I) - I          # phi^sigma (conjugate coefficients)
f    = lambda w: w - 2*I                 # K-linear, f^-1(w)=w+2i
finv = lambda w: w + 2*I
tau  = lambda w: conjugate(w)
x, y = symbols('x y', real=True); w = x + I*y
print("phi^sigma == f phi f^-1 :", simplify(expand(phis(w) - f(phi(finv(w)))))==0)
print("phi^sigma == tau phi tau^-1 :", simplify(expand(phis(w) - tau(phi(tau(w)))))==0)
A = lambda u: tau(finv(u))   # tau o f^-1
B = lambda u: finv(tau(u))   # f^-1 o tau
print("tau f^-1 commutes with phi:", simplify(expand(A(phi(w)) - phi(A(w))))==0, " diff =", simplify(expand(A(phi(w)) - phi(A(w)))))
print("f^-1 tau commutes with phi:", simplify(expand(B(phi(w)) - phi(B(w))))==0)
