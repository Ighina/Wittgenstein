# DR14 Thm 3.20: k mechs (e',d')-DP => (sqrt(2k ln(1/d''))e' + k e'(e^e'-1), k d' + d'')-DP
import numpy as np
worst=0
for eps in np.linspace(1e-4,1,200):
  for delta in [1e-12,1e-6,1e-3,0.1,0.5,1.0]:
    for k in [1,2,3,10,100,10**4,10**8]:
      for lg in (np.log, np.log2):
        ep = eps/(2*np.sqrt(2*k*lg(2/delta)))
        tot = np.sqrt(2*k*np.log(2/delta))*ep + k*ep*np.expm1(ep)
        worst=max(worst, tot/eps)
print('max total_eps/eps =',worst,' (<=1 required); delta total = k*delta/(2k)+delta/2 = delta')
