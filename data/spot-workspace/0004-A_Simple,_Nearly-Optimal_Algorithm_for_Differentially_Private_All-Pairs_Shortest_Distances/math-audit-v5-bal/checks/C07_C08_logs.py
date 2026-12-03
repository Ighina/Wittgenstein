import numpy as np
worst1=0;worst2=0
for lam in [1e-3,0.5,1,3,10]:
  for a in np.geomspace(2,1e12,300):
    for g in np.geomspace(1e-15,0.5,300):
      worst1=max(worst1, np.log(a**(1+lam)/g)/np.log(a/g)/(1+lam))
for a in np.geomspace(2,1e12,300):
  for g in np.geomspace(1e-15,0.5,300):
    for lg in (np.log,np.log2):
      worst2=max(worst2, lg(a/g)/(lg(a)*lg(1/g)))
print('E.2(1) max ratio/(1+lam) =',worst1,'(<=1)')
print('E.2(2) max ratio =',worst2,' bound 2/ln2=',2/np.log(2))
