import sympy as sp
# generic symmetric bilinear q; impose q(s,s)=0 complexly via real/imag parts: sigma=a+ib
a,b,e=sp.symbols('a b e')  # abstract; use Gram-matrix approach
# Basis {a,b,eta}; Gram entries: q(a,a)=q(b,b)=k>0, q(a,b)=0 (=> q(sigma)=0, q(sigma,sbar)=2k), eta isotropic, q(a,eta)=q(b,eta)=0 ((1,1) class)
k=sp.symbols('k',positive=True)
G=sp.Matrix([[k,0,0],[0,k,0],[0,0,0]])
t=sp.symbols('t'); x,y=sp.symbols('x y',real=True); t=x+sp.I*y
sig=sp.Matrix([1,sp.I,0]); eta=sp.Matrix([0,0,1])
v=sig+t*eta; vbar=v.conjugate()
q=lambda u,w:(u.T*G*w)[0]
print('q(s+t eta)=',sp.simplify(q(v,v)))
print('q(s+t eta, conj)=',sp.simplify(q(v,vbar)),' vs q(s,sbar)=',sp.simplify(q(sig,sig.conjugate())))
# now drop q(sigma,eta)=0 : show hypothesis needed
c=sp.symbols('c')
G2=sp.Matrix([[k,0,c],[0,k,0],[c,0,0]])
q2=lambda u,w:(u.T*G2*w)[0]
print('without q(sigma,eta)=0: q(s+t eta)=',sp.expand(q2(v,v)))
