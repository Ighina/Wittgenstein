from fractions import Fraction as F
import sympy as sp
S=[sp.pi/4,-sp.pi/4,3*sp.pi/4,-3*sp.pi/4]
mx=max(abs(s) for s in S); print("max |shift| =",mx,"ratio to pi/2 =",mx/(sp.pi/2))
r=F(2)/F(137,100); print("2/1.37 =",r,float(r),"gain% =",float((r-1)*100), ">=46%?", r>=F(146,100))
# Gray-mapped QPSK phase shifts: adjacent labels differ in 1 bit
gray={(0,0):sp.pi/4,(0,1):3*sp.pi/4,(1,1):-3*sp.pi/4,(1,0):-sp.pi/4}
print(gray)
