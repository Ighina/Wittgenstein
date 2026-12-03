import numpy as np
N=8
for T,L in [(10,2),(10,3),(10,5),(8,1),(8,3)]:
    # chip-rate phase trajectory per subcarrier: phase shift at start of symbol spread over L chips (causal pulse)
    rng=np.random.default_rng(0)
    Tc=1.0; nchips=3*T
    sig=np.zeros(nchips,complex)
    sym=rng.integers(0,4,(N,3))
    for n in range(N):
        ph=np.zeros(nchips); cur=0.0
        f=2*np.pi*n/N   # subcarrier on DFT bin
        inc=np.zeros(nchips)
        for s in range(3):
            target=2*np.pi*sym[n,s]/4
            d=(target-cur)%(2*np.pi); cur=target
            inc[s*T:s*T+L]+=d/L
        ph=np.cumsum(inc+f)
        sig+=np.exp(1j*ph)/1
    # window last N chips of symbol 1
    w=sig[T+T-N:2*T]; X=np.fft.fft(w)
    # ideal
    print("T",T,"L",L,"L<=T-N+1",L<=T-N+1,"|X| =",np.round(np.abs(X),3))
# example numbers
Tc=800e-9/70; print("chip ns",Tc*1e9,"spacing MHz",1/(64*Tc)/1e6,"total BW MHz",64/(64*Tc)/1e6,"pulse chips",91.4e-9/Tc)
