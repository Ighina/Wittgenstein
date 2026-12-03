import math
dB=lambda x:10*math.log10(x)
print("C19 BF 16:", round(dB(16),3), " T-fold 18.375:", round(dB(18.375),3), " reported 12.6/12.2 (rect), 12.5/12.1 (sq-sine)")
print("C21 BF 32:", round(dB(32),3), " T-fold 46:", round(dB(46),3), " rect-window FFT over N=32 samples ->", round(dB(32),3))
print("C22 70/50 =", 70/50, " -> 40% above 50 MHz edge; (70-50)/100 =", (70-50)/100)
print("C31 FFT improvement 20.9-18.3 =", round(20.9-18.3,2), "dB; AMF 9.7-9.7 =", 0.0)
