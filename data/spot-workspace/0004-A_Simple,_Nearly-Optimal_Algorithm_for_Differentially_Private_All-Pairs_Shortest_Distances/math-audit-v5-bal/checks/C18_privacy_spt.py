# Sealfon-style release on a shortest-path tree whose topology depends on the private weights.
# Graph z,a,b: w(z,a)=1, w(a,b)=0.4, w(z,b)=1.6 -> SPT from z is the path z-a-b.
# Neighbour w': w(z,b)=1.2 (l1 change 0.4 <= 1) -> SPT is the star z-a, z-b.
# Path (centroid a): outputs (d(z,a)+Y1, d(z,a)+Y1 + d(a,b)+Y2) = (1+Y1, 1.4+Y1+Y2)
# Star (centroid z): outputs (Y0+1+Y1, Y0+1.2+Y2)  (d(z,z)=0 released noisily too)
import mpmath as mp
b=mp.mpf(1)
f=lambda y: mp.e**(-abs(y)/b)/(2*b)
def dens_path(x1,x2): return f(x1-1)*f(x2-x1-mp.mpf('0.4'))
def dens_star(x1,x2): return mp.quad(lambda y0: f(y0)*f(x1-1-y0)*f(x2-mp.mpf('1.2')-y0),[-mp.inf,0,x1-1,mp.inf])
for L in [2,5,10,20,40]:
    x1=1+L; x2=mp.mpf('1.2')
    r=dens_star(x1,x2)/dens_path(x1,x2)
    print("L=%3d  density ratio star/path = %s   log ratio = %s"%(L,mp.nstr(r,6),mp.nstr(mp.log(r),6)))
# even without the shared Y0 (star outputs (1+Y1,1.2+Y2)): ratio = f(0.2-L... ) grows as e^{L/b}
