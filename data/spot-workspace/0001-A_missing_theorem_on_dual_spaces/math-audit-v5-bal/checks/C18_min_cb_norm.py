# Prop 2.3 check: real-linear T between complex Banach spaces, Min_C structures.
import numpy as np
rng=np.random.default_rng(0)
def opn(M): return np.linalg.norm(M,2)
# (a) proof step R: Min_R(C_r) -> Min_C(C)=C, T=id, row [1, i]
th=np.linspace(0,2*np.pi,20001)
# real contractive functionals on C: phi(z)=Re(conj(w) z), |w|<=1 ; extreme |w|=1
minR=max(np.hypot(np.cos(t),np.sin(t)) for t in th[::100])  # [Re w, Im w] row
print("(a) ||[1,i]|| in Min_R(C_r) =",minR," in C (=Min_C(C)) =",opn(np.array([[1,1j]])))
# (b) statement: X = l1_2(C), Y = C, T(z1,z2)=z1+conj(z2), ||T||=1
T=lambda z: z[0]+np.conj(z[1])
# ||T|| on unit ball of l1_2: sample extreme-ish points
best=0
for _ in range(200000):
    z=rng.normal(size=2)+1j*rng.normal(size=2); z/=np.abs(z).sum(); best=max(best,abs(T(z)))
print("(b) ||T|| approx",best)
x1=np.array([1,1]); x2=np.array([1j,-1j])
row=np.array([[T(x1),T(x2)]]); print("    ||[Tx1,Tx2]||_{M_{1,2}(C)} =",opn(row))
# Min_C norm: sup over w in Ball(l_inf_2) of ||[w.x1, w.x2]||; extreme points |w1|=|w2|=1
m=0
for a in th[::50]:
    for b in th[::50]:
        w=np.array([np.exp(1j*a),np.exp(1j*b)])
        m=max(m,opn(np.array([[w@x1,w@x2]])))
print("    ||[x1,x2]||_{M_{1,2}(Min_C(l1_2))} =",m," ratio =",opn(row)/m)
