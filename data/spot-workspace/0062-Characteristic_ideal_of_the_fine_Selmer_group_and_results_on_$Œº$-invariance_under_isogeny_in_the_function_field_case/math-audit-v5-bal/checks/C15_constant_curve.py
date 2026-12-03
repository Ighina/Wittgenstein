# Constant ordinary curve E/F_5 with 5 | #E(F_5): E(F_{5^{5^n}})[5^inf] grows with n, so
# E[p^inf](K_1) is infinite for K = F_5(t), K_1 = arithmetic Z_5-extension.
p=5
def count(a,b):
    sq={}
    for y in range(p): sq[y*y%p]=sq.get(y*y%p,0)+1
    return 1+sum(sq.get((x**3+a*x+b)%p,0) for x in range(p))
cands=[(a,b) for a in range(p) for b in range(p) if (4*a**3+27*b**2)%p and count(a,b)%p==0]
print("curves over F_5 with 5 | #E:",[(a,b,count(a,b)) for a,b in cands][:4])
a0,b0=cands[0]; N=count(a0,b0); t=p+1-N
print("E: y^2=x^3+%dx+%d, #E(F_5)=%d, trace=%d, ordinary=%s"%(a0,b0,N,t,t%p!=0))
def s(m):  # alpha^m+beta^m
    s0,s1=2,t
    for _ in range(m-1): s0,s1=s1,t*s1-p*s0
    return s1 if m>=1 else 2
def v(n):
    c=0
    while n%p==0: n//=p; c+=1
    return c
for n in range(0,4):
    m=p**n; Nm=p**m+1-s(m)
    print(f"n={n}: v_5(#E(F_5^(5^{n}))) = {v(Nm)}")
