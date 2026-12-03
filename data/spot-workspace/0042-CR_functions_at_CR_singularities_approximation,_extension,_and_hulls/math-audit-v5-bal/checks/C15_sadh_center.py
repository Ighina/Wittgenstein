# Lemma 3.8 / Remark 3.6 / X subset SADH_q(X): literal Definition 3.3 (strictly increasing ||phi_t(0)-q||, phi_0 = q, z = phi_1(0)).
import numpy as np
q = 0.0+0j
# (a) z = q: f(0)=||phi_0(0)-q|| = 0 and f(1)=||q-q|| = 0, so f cannot be strictly increasing on [0,1].
print("(a) z=q: f(0)=0, f(1)=0 -> strictly increasing impossible: q not in SADH_q(X) for ANY X")
# (b) X = closed unit disc in C, q=0. For z != 0, |z|<=1: constant discs phi_t = t*z are attached to X (boundary = {t z} in X),
#     center distance t|z| strictly increasing. So SADH_0(X) = closed disc minus {0}.
for z in [1e-1, 1e-3, 1e-6]:
    t = np.linspace(0,1,1001); f = t*abs(z)
    print(f"(b) z={z}: strictly increasing={np.all(np.diff(f)>0)}, boundary in X={abs(z)<=1}")
print("(b) points 1e-k in SADH_0(X) -> 0 not in SADH_0(X): SADH_0(X) not closed, not compact")
# (c) proof step 'add a small function linear in t': psi_t = phi_t + t*(p1-p2). For p1=q, p2=s*z, phi_t = t*p2:
p2 = 1e-3; p1 = 0.0
psi = lambda t: t*p2 + t*(p1-p2)
print("(c) p1=q: |psi_t(0)-q| =", [abs(psi(t)) for t in (0,0.5,1)], "-> constant, not strictly increasing")
# (d) p1 != q: center path with slowly growing radius while rotating; adding t*w can destroy monotonicity
t = np.linspace(0,1,20001)
r = np.where(t<0.5, t, 0.5+1e-3*(t-0.5)); th = np.where(t<0.5, 0, np.pi*(t-0.5)*2)
c = r*np.exp(1j*th)
print("(d) original strictly increasing:", np.all(np.diff(np.abs(c))>0))
p2v = c[-1]; p1v = p2v + 0.01  # p1 within 0.01 of p2
cc = c + t*(p1v-p2v)
d = np.diff(np.abs(cc-q))
print("(d) after adding t*(p1-p2): strictly increasing:", np.all(d>0), " min increment", d.min())
# (e) fix for p1 != q: psi = q + c*U*(phi - q), c=|p1-q|/|p2-q|, U unitary (here a rotation) -> c*f(t) strictly increasing
lam = abs(p1v)/abs(p2v); U = np.exp(1j*(np.angle(p1v)-np.angle(p2v)))
ce = lam*U*c
print("(e) scaled-rotated family: ends at p1:", np.isclose(ce[-1],p1v), " strictly increasing:", np.all(np.diff(np.abs(ce))>0))
