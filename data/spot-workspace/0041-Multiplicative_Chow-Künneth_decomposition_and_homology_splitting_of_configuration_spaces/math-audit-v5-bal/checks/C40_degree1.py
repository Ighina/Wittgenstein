# H^1(H_{g,n},Q)=0 for all n (Leray: E2^{1,0}=H^1(H_g,Q)=0 since H*(H_g,Q)=Q;
# E2^{0,1}=H^0(H_g, H^1(F(C,n)))=(V_1^{+n})^{Delta_g}=0 since the hyperelliptic involution acts by -1).
# Hence sum_lambda dim(sigma_lambda)*[t^1]h_lambda must be 0.  Check the tables.
import sympy as sp
L,t=sp.symbols('L t')
T3={'2':(1,1-L*t+(L**2+L)*t**2-(L**3+L**2)*t**3+L**3*t**4-L**4*t**5),
    '11':(1,L*t**2-L**2*t**3+L**3*t**4-L**4*t**5),
    '3':(1,1-L*t+(L**2+L)*t**2-L**3*t**3-L**5*t**6),'21':(2,L*t**2-L**2*t**3+L**3*t**4-L**4*t**5)}
for n,keys in [(2,['2','11']),(3,['3','21'])]:
    s=sum(T3[k][0]*sp.expand(T3[k][1]).coeff(t,1) for k in keys)
    print(f"n={n}: [t^1] of Poincare series of H_inf,{n} from Table 3 =",s)
D=1-L**2*t**2
N4='1-L*t+(L**2+L)*t**2-L**3*t**3+L**3*t**5-(L**5+L**4)*t**6+L**5*t**7'
s=sp.series(sp.sympify(N4,locals={'L':L,'t':t})/D,t,0,8).removeO()
print("Table 4 h_(4) series:",sp.collect(sp.expand(s),t))
