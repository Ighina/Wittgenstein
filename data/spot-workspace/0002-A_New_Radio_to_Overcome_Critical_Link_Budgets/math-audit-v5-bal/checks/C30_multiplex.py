import numpy as np
M=8  # max streams (min of tx/rx antennas)
for snr in [1,2,4,8,16,64,256,1024]:
  R=max(m*np.log2(1+snr/m) for m in range(1,M+1))
  print(f"SNR={snr:5d} best rate with <= {M} streams = {R:.3f}  rate/SNR={R/snr:.3f}")
