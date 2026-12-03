import numpy as np
# S = C\{1}, Sform = dz, o=0, L(z)=z (univalent). Exhaustion (i) holds: closure_S{|z|<=r}\{1} subset {|z|<r'} for r'>r.
# D(r) for r>1 = {|z|<r}\{1}: winding number of circle |z-1|=eps around the puncture is 1 -> loop not null-homotopic in D(r).
eps=0.1; t=np.linspace(0,2*np.pi,20001); g=1+eps*np.exp(1j*t)
print("loop stays in D(2):",np.all(np.abs(g)<2), " avoids 1:",np.all(np.abs(g-1)>0))
w=np.sum(np.diff(np.unwrap(np.angle(g-1))))/(2*np.pi); print("winding about puncture 1:",round(w,6))
print("C(1) = unit circle minus {1}: point 1 in C(1)? no (not in S); C(1) noncompact => not a closed curve")
# S2 = C\{1/2,1}, L=z^2-z: C(r) for r<1/4 has two components (around 0 and around 1)
r=0.1; xs=np.linspace(-1,2,3001); ys=np.linspace(-1.5,1.5,3001)
X,Y=np.meshgrid(xs,ys); Z=X+1j*Y; F=np.abs(Z*Z-Z)
inside=F<r
from scipy import ndimage
lab,n=ndimage.label(inside); print("components of {|z^2-z|<0.1} (in C):",n, "-> D(0.1) disconnected; the one near 1 is punctured in S")
