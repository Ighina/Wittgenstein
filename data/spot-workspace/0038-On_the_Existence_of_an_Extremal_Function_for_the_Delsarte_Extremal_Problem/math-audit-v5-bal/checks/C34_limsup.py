# lim a_n - liminf b_n == limsup (a_n - b_n) when a_n converges; check on tail-sampled sequences
import numpy as np
N=200000; n=np.arange(1,N+1)
tests={
 "osc b": (2+1/n, np.where(n%2==0,1.0,3.0)+1/np.sqrt(n)),
 "sin b": (1-1/n, np.sin(n)),
 "conv b":(np.full(N,5.0), 2+(-1.0)**n/n),
}
for k,(a,b) in tests.items():
    T=slice(N//2,None)
    A=a[-1]; liminf_b=b[T].min(); limsup_d=(a-b)[T].max()
    print(k, "lim a - liminf b =",round(A-liminf_b,4)," limsup(a-b)=",round(limsup_d,4))
