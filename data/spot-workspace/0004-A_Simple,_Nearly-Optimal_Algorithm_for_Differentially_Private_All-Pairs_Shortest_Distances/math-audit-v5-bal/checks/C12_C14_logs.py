import math, itertools
# C12: log(n^2/g) <= 2 log(n/g) for n>=2, g in (0,1/2]
worst=max(math.log(n*n/g)/math.log(n/g) for n in range(2,2000,7) for g in [0.5,0.25,1e-3,1e-9])
print("C12 max log(n^2/g)/log(n/g) =",worst)
# C14: c(1)=0, c(n) <= max(c(ceil(n/2)) [T_0 case], c(floor(n/2))+2): bound vs 2log2 n and 2 ln n
c={1:0}
for n in range(2,5000): c[n]=max(c[(n+1)//2], c[n//2]+2)
print("C14 base2 violations:",[n for n in c if c[n]>2*math.log2(n)+1e-9][:5])
print("C14 base-e violations (first):",[n for n in c if c[n]>2*math.log(n)][:5])
