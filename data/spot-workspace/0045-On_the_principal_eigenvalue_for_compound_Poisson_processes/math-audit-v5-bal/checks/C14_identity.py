# Lemma 4.5 identity: (1/|D|) int_D P_x(J1 in D) dx  vs  (1/|D|) int_D int_D j(x+u) du dx
# P_x(J1 in D) = P(x+J1 in D) = int_D j(u-x) du.  d=1, D=(0,1), j = uniform on (-h,h) (symmetric pdf).
from fractions import Fraction as F
import numpy as np
def exact(h):
    h=F(h)
    lhs = (1-(1-h)**2)/(2*h)      # area{|u-x|<h in [0,1]^2} / (2h)
    rhs = (h*h/2)/(2*h)           # area{x+u<h, x,u>0} / (2h)
    return lhs, rhs
for h in ['1/10','1/2']:
    l,r=exact(h); print('h=',h,' LHS (j(u-x)) =',l,float(l),'  RHS (j(x+u)) =',r,float(r))
# Monte Carlo cross-check, Gaussian j with sd 0.1
rng=np.random.default_rng(0); n=10**6
x=rng.random(n); u=rng.random(n)
g=lambda z: np.exp(-z**2/(2*0.01))/np.sqrt(2*np.pi*0.01)
print('Gaussian sd=0.1: LHS ~', g(u-x).mean(), ' RHS ~', g(x+u).mean())
# symmetric D=(-1/2,1/2): equal
x=x-0.5; u=u-0.5
print('D=(-1/2,1/2): LHS ~', g(u-x).mean(), ' RHS ~', g(x+u).mean())
