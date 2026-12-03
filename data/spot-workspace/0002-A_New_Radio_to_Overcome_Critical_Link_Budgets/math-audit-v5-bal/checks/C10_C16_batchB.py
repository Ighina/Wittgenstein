import sympy as sp, itertools
from fractions import Fraction as Fr
# C10/C11: M-PSK ratio count, transition pattern count
for M in range(1,13):
    for off in [Fr(0),Fr(1,2*M),Fr(1,7)]:
        # represent c*w^k by its phase in turns mod 1 (exact)
        A=[(off+Fr(k,M))%1 for k in range(M)]
        R={(a2-a1)%1 for a1 in A for a2 in A}
        pats={((b-a)%1,(e-b)%1) for a in A for b in A for e in A}
        assert len(R)==M and len(pats)==M*M,(M,len(R),len(pats))
print("C10/C11: |ratios|=M and |jump pairs|=M^2 for M=1..12, offsets 0, 1/(2M), 1/7 turns")
# C14: exp(-3 i pi/2) == exp(i pi/2)
print("C14:", sp.simplify(sp.exp(-3*sp.I*sp.pi/2)-sp.exp(sp.I*sp.pi/2)))
# C15: residues mod 4 (units of pi/2)
for S in [(0,-1,-2,-3),(1,0,-1,-2),(2,1,0,-1),(3,2,1,0)]:
    print("C15", S, sorted(k%4 for k in S))
# C16: windows [nL,nL+L) disjoint in Z/(ST) iff LN<=ST (exhaustive small)
ok=True
for ST in range(1,25):
  for L in range(1,ST):
    for N in range(1,10):
      occ=[0]*ST
      for n in range(N):
        for s in range(n*L,n*L+L): occ[s%ST]+=1
      if (max(occ)<=1)!=(L*N<=ST): ok=False;print("C16 fail",ST,L,N)
print("C16 staggered windows disjoint iff LN<=ST:",ok)
# C13: interval mismatch with paper's numbers T=18.375, N=16
for S in [8,16]:
    T=Fr(147,8);N=16
    print("C13 S=%d: S*T=%s, S*N=%d, sinusoidal samples dropped by SN bound = %s"%(S,S*T,S*N,S*T-S*N))
