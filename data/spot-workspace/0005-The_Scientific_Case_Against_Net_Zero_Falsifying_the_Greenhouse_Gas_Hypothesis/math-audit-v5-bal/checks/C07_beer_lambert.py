import numpy as np
# Beer-Lambert: transmitted I=I0 exp(-k c L); absorbed fraction A(c)=1-exp(-kc); absorbance log10(I0/I)=k c L/ln10 (linear in c)
k=1/400.0
for c in [0,100,200,400,800,1600,3200,6400]:
    absf=1-np.exp(-k*c); absorbance=k*c/np.log(10); logf=5.35*np.log(max(c,1e-9)/400) if c>0 else float('-inf')
    print(f"c={c:5d}  absorbed_frac={absf:.4f} (bounded by 1)  absorbance={absorbance:.3f} (linear)  5.35 ln(c/400)={logf:.3f} (unbounded)")
