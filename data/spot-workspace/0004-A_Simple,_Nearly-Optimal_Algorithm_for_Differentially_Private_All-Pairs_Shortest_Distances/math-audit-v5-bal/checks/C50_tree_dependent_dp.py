# Triangle z,a,b. w(z,a)=1, w(a,b)=1, w(z,b)=2+eta vs neighbour w'(z,b)=2-eta (l1 distance 2 eta <= 1).
# SPT from z: under w, b hangs below a (path z-a-b); under w', b is a child of z (star).
# Appendix A mechanism with noise scale b: path z-a-b: centroid a; release d(z,a)+Y1, d(a,b)+Y2;
#   outputs x_a = 1+Y1, x_b = x_a + 1 + Y2.   Star: centroid z; x_a = 1+Y1, x_b = 2-eta+Y2 (independent).
# Event S_R = {x_a - 1 in [R,R+1], x_b - x_a - 1 in [0,1]}.
from mpmath import mp, mpf, quad, exp
mp.dps = 30
def f(x, b): return exp(-abs(x)/b)/(2*b)
eta = mpf('0.01')
for bscale in [1, 10]:
    for R in [5, 20, 50, 100]:
        b = mpf(bscale)
        P1 = quad(lambda y: f(y, b), [R, R+1]) * quad(lambda y: f(y, b), [0, 1])
        P2 = quad(lambda y1: f(y1, b) * quad(lambda z: f(z + y1 + eta, b), [0, 1]), [R, R+1])
        print(f"b={bscale} R={R}: P_w(S)/P_w'(S) = {P1/P2}  (pure eps-DP needs <= e^eps for some fixed eps)")
