# Check (10) pointwise away from divisors. dd^c u = (i/2pi) u_{z zbar} dz^dzbar, u_{z zbar}=Lap(u)/4.
# Compare u_{z zbar} coefficients of both sides at generic points (high-precision numeric Laplacian).
import mpmath as mp
mp.mp.dps=40
f=lambda z: z**2+z/3+mp.mpf(1)/5
fp=lambda z: 2*z+mp.mpf(1)/3
h=lambda x,y: mp.e**(x*y/3)+x**2+1
A=[0,1,-2]; C=mp.mpf(7)/3
def d2(z,a): return abs(f(z)-a)**2/((1+abs(f(z))**2)*(1+a*a))
def FS(x,y): z=mp.mpc(x,y); return abs(fp(z))**2/(1+abs(f(z))**2)**2
def xi(x,y):
    z=mp.mpc(x,y); p=1
    for a in A: p*=d2(z,a)*mp.log(1/d2(z,a))**2
    return C*FS(x,y)/(2*h(x,y)*p)
def L4(u,x,y): return (mp.diff(u,(x,y),(2,0))+mp.diff(u,(x,y),(0,2)))/4
for (x,y) in [(mp.mpf('0.3'),mp.mpf('0.7')),(mp.mpf('-0.5'),mp.mpf('0.25'))]:
    lhs=L4(lambda s,t: mp.log(xi(s,t)),x,y)
    rhs=(len(A)-2)*FS(x,y)-L4(lambda s,t: mp.log(h(s,t)),x,y)
    for a in A: rhs-=2*L4(lambda s,t: mp.log(mp.log(1/d2(mp.mpc(s,t),a))),x,y)
    print('point',(float(x),float(y)),'lhs',mp.nstr(lhs,15),'rhs',mp.nstr(rhs,15))
