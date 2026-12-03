import numpy as np
for x in [0.01,0.1,1,10]:
  for K in [2,4,8]:
    bf=np.log2(1+x/K); ma=np.log2(1+x)/K
    print(f"SNR={x} K={K} BF(SNR/K)={bf:.5f} TISK(R/K)={ma:.5f} ratio={bf/ma:.4f}")
