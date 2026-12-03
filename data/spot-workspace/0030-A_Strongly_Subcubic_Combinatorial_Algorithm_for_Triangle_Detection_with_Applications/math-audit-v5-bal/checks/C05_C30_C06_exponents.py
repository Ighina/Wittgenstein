from fractions import Fraction as F
# C05: f(n)=n^{3-7/3}=n^{2/3}; n^3/f(n^{1/3}) exponent
print("C05 BMM exponent:", 3-F(2,3)*F(1,3), "==25/9:", 3-F(2,3)*F(1,3)==F(25,9))
# C30: 2+beta/3 at 7/3; also n^2*T(n^{1/3})
print("C30:", 2+F(7,3)/3, 2+F(7,3)/3==F(25,9))
# C06: saving n^k / Theorem-4 runtime for each residue
for k in range(3,13):
    l,r=divmod(k,3)
    run=r+F(7*l,3)
    th4={0:F(7*k,9),1:F(7*k+2,9),2:F(7*k+4,9)}[r]
    print(k,"runtime exp",run,"Thm4",th4,"match",run==th4,"saving",k-run,"claimed 2k/9",F(2*k,9),"ok" if k-run==F(2*k,9) else "SMALLER")
print("k=100 runtime exp", F(7*100+2,9))
