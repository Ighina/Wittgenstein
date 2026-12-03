import sympy as sp
t,n,x,a,b=sp.symbols('t n x a b',integer=True)
od=lambda a,b,t: a*b - t*(a+b) + t**2 + t
# C19 identity
print("C19 identity residual:", sp.expand(od(n,x,t)-(t*(t+1)-t*n+(n-t)*x)))
# h(x)=x+t is iso (Z,*)->(Z,odot_t)
print("iso residual:", sp.expand(od(a+t,b+t,t)-(a*b+t)))
# t absorbing for odot_t
print("t absorbing:", sp.expand(od(t,b,t)), sp.expand(od(a,t,t)))
# Z\{0} not closed under odot_t (t=2): 4 odot_2 1
print("4 odot_2 1 =", od(4,1,2))
# C22 / C20: {t} is odot_t-syndetic with F={t}: t^{-1}{t} = {y: t odot y = t} = Z
for T in range(-3,4):
    assert all(od(T,y,T)==T for y in range(-50,51))
print("{t} syndetic in (Z,odot_t) via F={t}: t^{-1}{t}=Z on window, t=-3..3")
# C20: n=t, B=Z -> n odot_t B = {t}
for T in [1,2,-3]:
    print("t=n=",T," image of B=[-20,20]:", sorted({od(T,y,T) for y in range(-20,21)}))
# finite sets are not additively PS: union over finite F of (A-f) is finite, cannot contain F'+x for |F'|>size
# C23: A = s odot_t C fails as equality: t=0, s=2, A=Z (window)
T,s=0,2
W=range(-30,31)
A=set(range(-200,201))
C={y for y in range(-100,101) if od(s,y,T) in A}
img={od(s,y,T) for y in C}
print("C23: t=0,s=2,A=Z: 1 in A:",1 in A," 1 in s odot C:",1 in img)
# C23 also with t=1,s=3, A=Z
T,s=1,3
C={y for y in range(-100,101) if od(s,y,T) in A}
img={od(s,y,T) for y in C}
print("C23: t=1,s=3: missing from s odot C in [-5,5]:",[z for z in range(-5,6) if z not in img])
