import numpy as np
x=np.concatenate([[0,1e-6,1e-3,0.01,0.1,0.5,1,2,10],np.random.rand(10000)*5])
d=x/np.log(2)-np.log2(1+x)
print("min gap",d.min(),"max (gap - x^2/(2ln2))",(d-x**2/(2*np.log(2))).max())
for s in [0.01,0.1,0.3]: print("SNR",s,"rel err of (10)",(s/np.log(2))/np.log2(1+s)-1)
