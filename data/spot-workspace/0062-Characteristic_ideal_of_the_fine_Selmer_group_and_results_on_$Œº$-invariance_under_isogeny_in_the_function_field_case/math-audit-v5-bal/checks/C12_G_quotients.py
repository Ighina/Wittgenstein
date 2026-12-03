# Check property (3)/(2) of the functor G at finite level:
# torsion of Z_p[T]/(f, omega_n) for f = Phi_m^e (and f = g^e coprime to all omega_n).
# Expected for f=Phi_m^e, n>=m: free rank deg Phi_m, p-torsion order = |Z_p[T]/(Phi_m^{e-1}, omega_n/Phi_m)|
# (e=1 -> torsion 0); these torsion groups form the system whose limit is Lambda/Phi_m^{e-1}.
from sympy import symbols, Poly, ZZ, cyclotomic_poly, factorint, rem, quo, expand
from sympy.matrices.normalforms import smith_normal_form
from sympy import Matrix
T=symbols('T')
def omega(p,n): return Poly((T+1)**(p**n)-1,T,domain=ZZ)
def Phi(p,m): return Poly(T,T,domain=ZZ) if m==0 else Poly(cyclotomic_poly(p**m,T).subs(T,T+1),T,domain=ZZ)
def quot_invariants(f,g,p):
    # Z[T]/(f,g), f monic: cokernel of mult-by-g on Z[T]/(f)
    D=f.degree(); cols=[]
    for i in range(D):
        r=(g*Poly(T**i,T,domain=ZZ)).rem(f)
        c=r.all_coeffs()[::-1]; c=c+[0]*(D-len(c)); cols.append(c)
    M=Matrix(cols).T
    S=smith_normal_form(M,domain=ZZ)
    d=[abs(S[i,i]) for i in range(D)]
    free=sum(1 for x in d if x==0)
    ptors=1
    for x in d:
        if x not in (0,1): ptors*=p**factorint(x).get(p,0)
    return free,ptors
def ptors_order(f,g,p):
    return quot_invariants(f,g,p)[1]
p=3
for m in range(0,3):
  for e in range(1,4):
    for n in range(m,m+2):
      f=Phi(p,m)**e; w=omega(p,n)
      free,pt=quot_invariants(f,w,p)
      if e==1: exp=1
      else: exp=ptors_order(Phi(p,m)**(e-1), w.quo(Phi(p,m)), p)
      print(f"m={m} e={e} n={n}: free rank {free} (deg Phi_m={Phi(p,m).degree()}), p-torsion {pt}, expected {exp}", "OK" if (free==Phi(p,m).degree() and pt==exp) else "MISMATCH")
# property (2): g = T-2 (root 2, 1+T=3 not a root of unity), coprime to all omega_n
g=Poly(T+1-4,T,domain=ZZ)  # 1+T = 4 : 4 is not a p-power root of unity
for e in (1,2):
  for n in range(0,3):
    free,pt=quot_invariants(g**e,omega(p,n),p)
    print(f"g=T-3, e={e}, n={n}: free {free}, p-torsion {pt}")
