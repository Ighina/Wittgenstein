import sympy as sp
A,k=sp.symbols('A kappa0',positive=True)
E=(k-1)*A**2/(4*sp.pi*A-k*A**2)
print("lb - 1/(1+E) =", sp.simplify((4*sp.pi*A-k*A**2)/(4*sp.pi*A-A**2)-1/(1+E)))
