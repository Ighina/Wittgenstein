# DH(X) for X of eq.(8). Any attached disc has connected boundary image -> in X1 or X2.
# |phi2| = 1 on the circle and phi2(circle) inside a closed half circle => phi2 finite Blaschke product
# that is not onto the circle => constant c. X1: Im c >= 0, |phi1|<=1. X2: Im c < 0 (strict!), |phi1|<=2.
import numpy as np
def in_eq9(z1, z2):
    return (abs(abs(z2)-1) < 1e-12) and ((abs(z1) <= 1 and z2.imag >= 0) or (abs(z1) <= 2 and z2.imag <= 0))
def in_true_DH(z1, z2):
    return (abs(abs(z2)-1) < 1e-12) and ((abs(z1) <= 1 and z2.imag >= 0) or (abs(z1) <= 2 and z2.imag < 0))
for p in [(1.5+0j, 1+0j), (2+0j, -1+0j), (0.5+0j, 1+0j), (1.5+0j, -1j)]:
    print(p, "in RHS of (9):", in_eq9(*p), " in DH(X):", in_true_DH(*p))
# Blaschke: nonconstant finite Blaschke product is onto the circle -> Im takes both signs
z = np.exp(1j*np.linspace(0, 2*np.pi, 1001)); b = (z-0.3)/(1-0.3*z)
print("nonconstant Blaschke image Im range:", b.imag.min().round(3), b.imag.max().round(3))
