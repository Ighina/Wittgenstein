# Additive model of Gal(k~/k)=Z_p^3, basis (gamma,x,y); columns = images of basis vectors.
import sympy as sp
a,b,c,d=sp.symbols('a b c d')
# sigma: gamma->gamma+a x+c y, x->y, y->x ; tau: gamma->gamma+b x+d y, x->-y, y->-x
S=sp.Matrix([[1,0,0],[a,0,1],[c,1,0]])
T=sp.Matrix([[1,0,0],[b,0,-1],[d,-1,0]])
print("sigma^2 =",(S*S).applyfunc(sp.expand).tolist())
print("tau^2   =",(T*T).applyfunc(sp.expand).tolist())
S2=S.subs(c,-a); T2=T.subs(d,b)
print("sigma^2 after c=-a:",(S2*S2).applyfunc(sp.expand)==sp.eye(3))
print("tau^2 after d=b:",(T2*T2).applyfunc(sp.expand)==sp.eye(3))
print("sigma tau == tau sigma:",(S2*T2-T2*S2).applyfunc(sp.expand)==sp.zeros(3))
J=S2*T2
print("J =",J.tolist(), " J(gamma) =",list(J[:,0]))
print("J on <x,y> is -1:",J[1:,1:]==-sp.eye(2))
print("tau(gamma)=",list(T2[:,0]))
# K(G) analogue for (2,2) case: rows over basis [g,x],[g,y],[x,y]
K=sp.Matrix([[1,0,0],[0,1,a],[-1,0,b-a],[0,-1,-b]])
print("K rref:",K.rref()[0].tolist())
# A(k) presentation: <gamma,x,y>/<I_p,I_q,I_pbar,I_qbar>
A=sp.Matrix([[1,0,0],[1,a,-a],[1,a+b,b-a],[1,b,b]])
M=A[1:,:]-sp.Matrix([[1,0,0]]*3)
print("A(k) relations mod gamma:",M[:,1:].tolist()," det of rows1,3:",sp.Matrix([[a,-a],[b,b]]).det())
