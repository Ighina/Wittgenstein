# Lemma 3.6 with SIGNED k (no k>=0), Euclidean C, dz, gamma=1. Radial k=phi(|z|), m(t)=int_{D(t)} k = t^2(1+sin(e^t)/2) >0.
# phi = m'/(2 pi t). A(r)=int_1^r m(t)/t dt in [ (r^2-1)/4 , 3(r^2-1)/4 ].  E_k(r)=phi(r) (||dz||=1, uniform harmonic measure)
import mpmath as mp
mp.mp.dps=60
def phi(r):
    mprime=2*r*(1+mp.sin(mp.e**r)/2)+r**2*mp.e**r*mp.cos(mp.e**r)/2
    return mprime/(2*mp.pi*r)
d=1
for n in [40,41,42]:
    N=4000; cnt=0
    for i in range(N):
        r=mp.mpf(n)+mp.mpf(i)/N
        Aup=mp.mpf(3)*(r**2-1)/4
        bound=r**d*Aup**((1+d)**2)/(2*mp.pi)  # upper bound for RHS
        if phi(r)>bound: cnt+=1
    print("delta=1, r in [%d,%d): fraction where E_k > RHS = %.3f"%(n,n+1,cnt/N))
print("k changes sign (m' <0 where cos(e^r)<<0); A_k>0. Bad set has density ~1/3 per unit -> infinite measure.")
