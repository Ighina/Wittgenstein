# (rA')' <= (rA')^(1+d) g ; A' <= A^(1+d) g ; (rA')' >= 2 pi r E / s  =>  E <= s r^d g^(2+d) A^((1+d)^2)/(2 pi)
import random, math
worst=-1
for _ in range(200000):
    d=random.uniform(1e-3,3); r=math.exp(random.uniform(-3,3)); g=math.exp(random.uniform(-3,3))
    A=math.exp(random.uniform(-3,3)); s=math.exp(random.uniform(-3,3))
    Ap=random.uniform(0,1)*A**(1+d)*g          # A' <= A^(1+d) g
    B=r*Ap                                       # B = rA'
    Bp=random.uniform(0,1)*B**(1+d)*g            # (rA')' <= B^(1+d) g
    E=random.uniform(0,1)*Bp*s/(2*math.pi*r)     # from (rA')' >= 2 pi r E/s
    bound=s*r**d*g**(2+d)*A**((1+d)**2)/(2*math.pi)
    worst=max(worst,E/bound)
print("C27: max E/bound over 2e5 random admissible instances =",worst,"(<=1 means algebra OK)")
