import sympy as sp
from fractions import Fraction as F
X=sp.symbols('X')
for q in range(1,6):
    a=sp.symbols(f'a1:{q+1}')
    A=[1/sp.prod([a[j]-a[i] for i in range(q) if i!=j]) for j in range(q)]
    Q=1/sp.prod([X-ai for ai in a]); S=sum(A[j]/(X-a[j]) for j in range(q))
    ok9=sp.simplify(sp.together(Q-S))==0
    ok12=all(sp.simplify(S-A[j]/(X-a[j])*(1+sum(A[i]/A[j]*(X-a[j])/(X-a[i]) for i in range(q) if i!=j)))==0 for j in range(q))
    print("q",q,"C09 identity:",ok9,"C12 factorisation:",ok12)
# C13 intermediate: worst archimedean case |1+dev| >= ((2q-1)/(2q))^(q-1) vs q/(2q-1)
bad=[q for q in range(2,2000) if not F(2*q-1,2*q)**(q-1) > F(q,2*q-1)] if False else None
import math
bad=[q for q in range(2,5000) if not (q-1)*math.log((2*q-1)/(2*q)) > math.log(q/(2*q-1))]
print("C13 intermediate worst-case failures for q<5000:",bad)
