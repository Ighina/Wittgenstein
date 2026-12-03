# C74: which inertia lines I_j lie in Q_p-span(I_2,I_3)? (=> p_j ramifies in k^(3)/k^(2))
from sympy import symbols, Matrix, factor, groebner
import itertools
a,b,c=symbols('a b c')
V={'I1':[1,0,0,0],'I2':[1,-b-c,a-c,a+b],'I3':[1,a-c,a+b,b+c],'Ib1':[1,a-b-c,a+b-c,a+b+c],'Ib2':[1,a,b,c],'Ib3':[1,-b,-c,a]}
for j in ['I1','Ib1','Ib2','Ib3']:
    M=Matrix([V[j],V['I2'],V['I3']]).T
    mins=[factor(M[list(r),:].det()) for r in itertools.combinations(range(4),3)]
    print(j, mins)
