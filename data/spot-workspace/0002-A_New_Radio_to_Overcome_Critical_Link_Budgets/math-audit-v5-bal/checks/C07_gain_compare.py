# Compare per-symbol SNR: transmit beamforming vs diag(x)F (unit-modulus DFT rows), T=N,
# same total transmit power P per time slot, |h_n|=1, AWGN variance s2 per slot.
import numpy as np
rng=np.random.default_rng(1)
P,s2,trials=1.0,1.0,20000
for N in [2,4,8,16]:
    T=N
    h=np.exp(2j*np.pi*rng.random(N))
    # beamforming: phi = sqrt(P/N) * conj(h) (phase-only), ||phi||^2 = P
    phi=np.sqrt(P/N)*h.conj()
    snr_bf=abs(h@phi)**2/s2
    # TISK: each antenna amplitude sqrt(P/N), row f_n unit modulus, length T
    F=np.exp(2j*np.pi*np.outer(np.arange(T),np.arange(T))/T)
    a=np.sqrt(P/N)
    x=np.exp(2j*np.pi*rng.random(N))
    y=(h*a*x)@F[:N]
    # matched filter for symbol m: (y+noise) f_m^H / ||f_m||
    m=0
    sig=y@F[m].conj()/np.sqrt(T)
    snr_tisk=abs(sig)**2/s2
    # empirical noise check
    noise=(rng.normal(size=(trials,T))+1j*rng.normal(size=(trials,T)))*np.sqrt(s2/2)
    nv=np.var(noise@F[m].conj()/np.sqrt(T))
    print(f"N=T={N}: SNR_BF={snr_bf:.3f}  SNR_TISK={snr_tisk:.3f} (noise var after MF {nv:.3f})  ratio BF/TISK={snr_bf/snr_tisk:.3f}  single-antenna ref={P/s2:.3f}")
