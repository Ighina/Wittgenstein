import mpmath as mp
mp.mp.dps=40
for kap in [1,2]:
  for A in [mp.mpf('1e-2'),mp.mpf('1e-4'),mp.mpf('1e-6'),mp.mpf('1e-8')]:
    lhs=mp.sqrt(4*mp.pi*A-kap*A**2); rhs=mp.sqrt(4*mp.pi*A-kap*A**3/(4*mp.sqrt(mp.pi)))
    corr=mp.sqrt(4*mp.pi*A)-kap*A**1.5/(4*mp.sqrt(mp.pi))
    print(f"kappa={kap} A={mp.nstr(A,3)} (lhs-rhs)/A^2={mp.nstr((lhs-rhs)/A**2,8)}  (lhs-rhs)/A^1.5={mp.nstr((lhs-rhs)/A**1.5,8)}  -1/(4sqrt(pi))*kappa={mp.nstr(-kap/(4*mp.sqrt(mp.pi)),8)}  (lhs-correct)/A^2={mp.nstr((lhs-corr)/A**2,6)}")
