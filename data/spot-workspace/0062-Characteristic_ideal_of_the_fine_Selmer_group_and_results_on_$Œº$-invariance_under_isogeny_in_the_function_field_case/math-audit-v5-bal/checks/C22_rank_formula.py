# rank E(L_n) = r p^n + sum_{m<=n} e_m phi(p^m)  (coinvariant ranks of Lambda^r + sum Lambda/Phi_m^{e_m};
# rank of (Lambda/Phi_m)/omega_n = deg Phi_m = phi(p^m) if m<=n, else 0 (finite)).
import random
from sympy import totient
random.seed(2)
for trial in range(300):
    p=random.choice([3,5,7]); r=random.randint(0,3); e=[random.randint(0,3) for _ in range(6)]+[0]*40
    rk=lambda n: r*p**n+sum(e[m]*int(totient(p**m)) for m in range(n+1))
    for n in range(1,8):
        assert (rk(n)-rk(n-1))//int(totient(p**n)) - r == e[n] and (rk(n)-rk(n-1))%int(totient(p**n))==0
    # limit rank/p^n -> r
    assert abs(rk(30)/p**30 - r) < 1e-6
print("telescoping e_n = (rk_n - rk_{n-1})/phi(p^n) - r and r = lim rk_n/p^n: OK on 300 random instances")
print("without -r (Thm 1.1/Prop 4.6 formula) the identity needs r=0: e.g. p=3,r=1,e=0 -> (rk1-rk0)/phi(3) =",(3-1)//2)
