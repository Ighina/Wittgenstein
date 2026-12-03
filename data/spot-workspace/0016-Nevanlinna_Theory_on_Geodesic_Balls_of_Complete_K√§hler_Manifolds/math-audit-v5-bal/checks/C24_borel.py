# Lemma 3.5. (a) weak reading gamma in L^1_loc of OPEN (0,R) only: gamma=1/r, R=inf, h=r^p. (b) strong reading: bound h(r0)^-d/d.
import mpmath as mp
p=mp.mpf(1); d=mp.mpf('0.5')
# E = {h' > h^(1+d) gamma} = {p r^(p-1) > r^(p(1+d)-1)} = {r^(p d) < p} = (0, p^(1/(p d)))
edge=p**(1/(p*d)); print("weak reading: E contains (0,%s); int_E dr/r = infinity"%mp.nstr(edge,5))
# strong reading numerical check: gamma=1 on (0,inf), h=exp(r): E={e^r > e^{(1+d)r}} = empty for r>0
h=lambda r: r**3+1; hp=lambda r: 3*r**2
E=[i/1000 for i in range(1,200000) if hp(i/1000)>h(i/1000)**(1+d)]
print("strong reading, gamma=1, h=r^3+1, d=.5: |E| ~",len(E)/1000,"<= h(r0)^-d/d bound for r0->0:",1/d)
