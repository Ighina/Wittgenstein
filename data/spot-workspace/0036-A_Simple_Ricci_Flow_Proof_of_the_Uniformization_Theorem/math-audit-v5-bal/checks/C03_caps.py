import sympy as sp
rho,K,r=sp.symbols('rho K r',positive=True)
A=2*sp.pi*(1-sp.cos(rho)); L=2*sp.pi*sp.sin(rho)
print("round cap L^2-(4piA-A^2):",sp.simplify(L**2-(4*sp.pi*A-A**2)))
print("A range: A(0+)=",sp.limit(A,rho,0,'+')," A(pi-)=",sp.limit(A,rho,sp.pi,'-'), " dA/drho=",sp.diff(A,rho))
# curvature-K cap (C04 check, constant curvature model)
AK=2*sp.pi*(1-sp.cos(sp.sqrt(K)*r))/K; LK=2*sp.pi*sp.sin(sp.sqrt(K)*r)/sp.sqrt(K)
print("K-cap L^2-(4piA-KA^2):",sp.simplify(sp.expand_trig(LK**2-(4*sp.pi*AK-K*AK**2))))
