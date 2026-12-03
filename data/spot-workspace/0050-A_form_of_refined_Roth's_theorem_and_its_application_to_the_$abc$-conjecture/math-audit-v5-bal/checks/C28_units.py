# kappa=Q(sqrt2): y=(1+sqrt2)^n is an algebraic integer (a unit); embeddings y, ybar=(1-sqrt2)^n.
from sympy import sqrt, expand, N
for n in [1,2,5,10,20,40]:
    y=expand((1+sqrt(2))**n); yb=expand((1-sqrt(2))**n)
    print(n, "|y|_1/|y|_2 =", N(abs(y)/abs(yb),15), " norm =", expand(y*yb))
