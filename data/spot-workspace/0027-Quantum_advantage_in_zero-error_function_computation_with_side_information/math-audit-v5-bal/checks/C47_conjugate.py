# Lovasz umbrella for C5 (non-adjacent vertices orthogonal), then complex phases on u_i.
import numpy as np
n=5
# h^2 + (1-h^2) cos(4pi/5) = 0
C=np.cos(4*np.pi/5); h=np.sqrt(-C/(1-C)); r=np.sqrt(1-h*h)
Uv=[np.array([h, r*np.cos(2*np.pi*k/5), r*np.sin(2*np.pi*k/5)]) for k in range(n)]
# vertices ordered so non-adjacent in C5 (i, i+2) are consecutive in this ordering: vertex v at position k=2v mod 5
c=np.array([1.0,0,0])
adj=lambda i,j: (i-j)%5 in (1,4)
for i in range(n):
  for j in range(n):
    if i!=j and not adj(i,j): assert abs(Uv[i]@Uv[j])<1e-12,(i,j)
theta_val=max(1/abs(c@u)**2 for u in Uv); print("theta(C5)=",theta_val, "sqrt5=",np.sqrt(5))
rng=np.random.default_rng(1)
ph=np.exp(1j*rng.uniform(0,2*np.pi,n))
u=[ph[i]*Uv[i].astype(complex) for i in range(n)]
ip=lambda a,b: np.vdot(a,b)  # a^dagger b
def build(conj):
  A=np.eye(n,dtype=complex)
  for i in range(n):
    for j in range(n):
      if i!=j:
        d=(np.conj(ip(c,u[i])) if conj else ip(c,u[i]))*ip(c,u[j])
        A[i,j]=1-ip(u[i],u[j])/d
  return A
for conj,name in [(False,"paper formula"),(True,"with conjugate")]:
  A=build(conj)
  w=[ (c-u[i]/ip(c,u[i])) for i in range(n)]
  err=max(abs(-A[i,j]-ip(w[i],w[j])) for i in range(n) for j in range(n) if i!=j)
  print(name,": ||A-A^H||=",np.abs(A-A.conj().T).max()," max|-a_ij - w_i^H w_j|=",err)
  if conj: print("  lambda_max=",np.linalg.eigvalsh(A).max())
  print("  A[0,1]=",A[0,1]," conj(A[1,0])=",np.conj(A[1,0]))
