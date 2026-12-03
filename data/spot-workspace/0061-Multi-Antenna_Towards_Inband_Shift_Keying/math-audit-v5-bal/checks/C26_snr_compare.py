import numpy as np
rng=np.random.default_rng(0)
N=64; Ptot=1.0; sigma2=1.0; L=2000   # per-chip noise variance (full bandwidth), total transmit power Ptot
theta=rng.uniform(0,2*np.pi,N)          # LoS channel phases, |h_i|=1
# Beamforming: each antenna amplitude sqrt(Ptot/N), phase-aligned (needs CSI); one QPSK symbol per chip
s=(rng.choice([-1,1],L)+1j*rng.choice([-1,1],L))/np.sqrt(2)
a=np.sqrt(Ptot/N)
r=(N*a)*s+np.sqrt(sigma2/2)*(rng.standard_normal(L)+1j*rng.standard_normal(L))
snr_bf=np.mean(np.abs(N*a*s)**2)/sigma2
# MA-TISK idealised: antenna k sends tone k (subcarrier k) with symbol s_k, constant over N-chip window; FFT bin k
nb=L//N; snrs=[]
for _ in range(nb):
    sk=(rng.choice([-1,1],N)+1j*rng.choice([-1,1],N))/np.sqrt(2)
    t=np.arange(N)
    x=sum(a*np.exp(1j*theta[k])*sk[k]*np.exp(2j*np.pi*k*t/N) for k in range(N))
    noise=np.sqrt(sigma2/2)*(rng.standard_normal(N)+1j*rng.standard_normal(N))
    y=np.fft.fft(x+noise)/N
    sig=a*np.exp(1j*theta)*sk
    snrs.append(np.mean(np.abs(sig)**2)/np.mean(np.abs(y-sig)**2))
snr_mt=np.mean(snrs)
print("symbols per chip: BF=1, MA-TISK=N/N=1")
print("BF SNR (dB): %.2f  MA-TISK SNR (dB): %.2f  difference: %.2f dB  (10log10 N = %.2f)"%(10*np.log10(snr_bf),10*np.log10(snr_mt),10*np.log10(snr_bf/snr_mt),10*np.log10(N)))
print("single antenna, power Ptot, 1 sym/chip SNR (dB): %.2f"%(10*np.log10(Ptot/sigma2)))
