# C26: check int_D P_x(J in D) dx  vs  J(1_{-D},1_D,1_A) = int (1_{-D}*1_D) 1_A, J uniform on A (d=1, exact piecewise via fine grid)
import numpy as np
h=1e-3
x=np.arange(-10,10,h)
def ind(iv): 
    return sum(((x>a)&(x<b)).astype(float) for a,b in iv)
D=[(0,1),(2,3.5)]; A=[(-0.5,2.5)]
lenA=3.0
oD=ind(D); omD=ind([(-b,-a) for a,b in D]); oA=ind(A)
# lhs: int_D int 1_D(x+z) 1_A(z)/|A| dz dx
corr=np.correlate(oD,oD,mode='same')*h   # c(z)=int 1_D(x)1_D(x+z)dx (symmetric anyway)
lhs=np.sum(corr*oA)*h/lenA
conv=np.convolve(omD,oD,mode='same')*h
Jval=np.sum(conv*oA)*h
print("LHS int_D A(x,1,D)dx =",round(lhs,4))
print("J(1_-D,1_D,1_A)      =",round(Jval,4))
print("J/|A|                =",round(Jval/lenA,4))
