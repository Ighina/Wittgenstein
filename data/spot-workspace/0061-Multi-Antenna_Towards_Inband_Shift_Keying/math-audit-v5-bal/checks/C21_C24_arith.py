from fractions import Fraction as F
import math
N,T=64,70; Rs=F(125,100)*10**6
print("C21 rate Mbit/s:", N*Rs*2/10**6, " period ns:", 1/Rs*10**9)
Tc=(1/Rs)/T
print("C22/C23 chip ns:", float(Tc*1e9), " 91.4/chip =", 91.4e-9/float(Tc))
# GMSK BT=0.1: gaussian sigma in chips
sig=math.sqrt(math.log(2))/(2*math.pi*0.1); print("  Gaussian sigma (chips):", sig, " +-3sigma span:", 6*sig)
print("C23 spacing MHz 1/(N Tc):", float(1/(N*Tc))/1e6, " total band MHz:", N*float(1/(N*Tc))/1e6)
print("C24 10log10 N =",10*math.log10(N)," 10log10 T =",10*math.log10(T))
print("C27 symbol period at fixed B=87.5MHz, T/N=70/64, N=16,64,256 (ns):",[ (T/64*n)/87.5e6*1e9 for n in (16,64,256)])
