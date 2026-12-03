# ||zeta,a||^2 = |zeta-a|^2/((1+|zeta|^2)(1+|a|^2)) equals 1 at the antipode a* = -1/conj(a).
# Phi density near a* ~ 1/(||.||^2 log^2 ||.||^{-2}) * FS density: test integrability of int_{|zeta-a*|<eps}.
import mpmath as mp
a=0  # antipode of 0 is infinity; use chart w=1/zeta: ||w-chart|| ; simpler: a=1, antipode -1
a=1.0; ast=-1.0
def d2(z): return abs(z-a)**2/((1+abs(z)**2)*(1+a*a))
def dens(z):
    D=d2(z); return (1/(1+abs(z)**2)**2)/(D*mp.log(1/D)**2)
print('||ast,a||^2 =',d2(ast))
for eps in [1e-1,1e-2,1e-3,1e-4]:
    # polar integral over annulus eps<rho<0.1 around antipode
    I=mp.quad(lambda rho: rho*mp.quad(lambda t: dens(ast+rho*mp.e**(1j*t)),[0,mp.pi,2*mp.pi]),[eps,0.1])
    print('eps=%g  integral over eps<|z-a*|<0.1 = %s'%(eps,mp.nstr(I,8)))
