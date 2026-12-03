from mpmath import mp, mpf, power
mp.dps=30
print("C35 2^(2.372/3) =", power(2, mpf('2.372')/3), "<= 1.730:", power(2, mpf('2.372')/3) <= mpf('1.730'))
print("C40 2^(7/9) =", power(2, mpf(7)/9), "< 1.715:", power(2, mpf(7)/9) < mpf('1.715'))
from fractions import Fraction
print("C40 exact: 2^7 =",2**7," 1.715^9 =", float(Fraction(1715,1000)**9), 2**7 < Fraction(1715,1000)**9)
print("C35 exact: 2^2.372 vs 1.730^3:", 2**2.372, 1.730**3)
