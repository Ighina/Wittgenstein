import sympy as sp
x1,y1,x2,y2,eps=sp.symbols('x1 y1 x2 y2 epsilon',real=True)
r=eps*(x1**2+y1**2+x2**2+y2**2)+(x1**2+y1**2)**2-(x2**2+y2**2)**2
# complex Hessian d^2 r / dz_j dzbar_k = (1/4)(r_xx + r_yy) etc
def L(j,k):
    X=[x1,x2];Y=[y1,y2]
    return sp.simplify(sp.Rational(1,4)*(sp.diff(r,X[j],X[k])+sp.diff(r,Y[j],Y[k])+sp.I*(sp.diff(r,X[j],Y[k])-sp.diff(r,Y[j],X[k]))))
H=sp.Matrix(2,2,lambda j,k:L(j,k))
print("Levi(complex Hessian of rho) =",H)
print("at 0:",H.subs({x1:0,y1:0,x2:0,y2:0}))
# eps=0 affine discs: (a, r*zeta, w0) with Im w0=|a|^4-r^4 attached
import cmath,random
for _ in range(3):
    a=complex(random.random(),random.random())*0.3; rr=0.2; w0=complex(0.7,abs(a)**4-rr**4)
    errs=[abs(w0.imag-(abs(a)**4-abs(rr*cmath.exp(1j*t))**4)) for t in [0.1*i for i in range(63)]]
    print("affine disc attach residual",max(errs))
