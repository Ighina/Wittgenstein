from fractions import Fraction as F
# C17
N,rs,b=16,5_000_000,2
print("C17 rate", N*rs*b, "period ns", F(10**9,rs))
# C18: sample rate T/Tsym, spacing = sample rate / N (eq.7: n/N cycles per sample)
T=F(18375,1000); Tsym=F(200,10**9)
fs=T/Tsym; sp=fs/N
print("C18 sample rate MHz", float(fs/1e6), "spacing MHz", float(sp/1e6), "occupied N*sp MHz", float(N*sp/1e6))
print("C18 FFT window ns (N samples)", float(N/fs*1e9), "transition budget ns", float((T-N)/fs*1e9))
# C20
N2,rs2=32,2_000_000; T2=46; Tsym2=F(1,rs2)
print("C20 rate", N2*rs2*2, "period ns", Tsym2*10**9)
fs2=T2/Tsym2; sp2=fs2/N2
print("C20 spacing MHz", float(sp2/1e6), "occupied", float(N2*sp2/1e6), "FFT window ns", float(N2/fs2*1e9), "transition ns", float((T2-N2)/fs2*1e9))
