import sympy as sp
P,V,n,R,T,m,M,rho=sp.symbols('P V n R T m M rho',positive=True)
# PV=nRT, n=m/M, rho=m/V  -> T
Tsol=sp.solve(sp.Eq(P*V,(m/M)*R*T),T)[0]
print("C01: T from PV=nRT with n=m/M:",Tsol," ; substitute V=m/rho:",sp.simplify(Tsol.subs(V,m/rho)))
print("C01: equals PM/(rho R)?",sp.simplify(Tsol.subs(V,m/rho)-P*M/(rho*R))==0)
# Units: base dims (kg, m, s, K, mol)
def d(kg=0,m=0,s=0,K=0,mol=0): return sp.Matrix([kg,m,s,K,mol])
J=d(kg=1,m=2,s=-2); Pa=d(kg=1,m=-1,s=-2)
R_true=J+d(K=-1,mol=-1)
R_paper=d(m=3,K=-1,mol=-1)+d(kg=1)   # "m^3 K^-1 mole^-1 kg"
print("C02: true R dims [kg,m,s,K,mol]:",list(R_true)," paper's R dims:",list(R_paper)," equal?",R_true==R_paper)
# T dims from Eq.2 with P in Pa, M in kg/mol, rho in kg/m^3
M_dim=d(kg=1,mol=-1); rho_dim=d(kg=1,m=-3)
print("C02: T dims with true R:",list(Pa+M_dim-rho_dim-R_true))
print("C02: T dims with paper's R:",list(Pa+M_dim-rho_dim-R_paper))
# numeric: kPa and g/mol
for name,Pk,Mg,r in [("Earth",101.3,28.97,1.225),("Venus",9200,43.45,65.0)]:
    print(f"  {name}: T = P[kPa]*M[g/mol]/(rho*8.314) = {Pk*Mg/(r*8.314):.1f} K; P/rho = {Pk/r:.1f}")
