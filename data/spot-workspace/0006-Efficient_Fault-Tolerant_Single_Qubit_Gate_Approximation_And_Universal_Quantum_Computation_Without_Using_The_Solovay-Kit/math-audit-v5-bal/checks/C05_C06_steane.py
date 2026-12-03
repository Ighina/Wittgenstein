import itertools, numpy as np, sympy as sp
def ket(l,a,b,c):  # Eq. (5) ordering, + is mod 2
    return (l^a^b^c, l^a^b, l^a^c, l^a, l^b^c, l^b, l^c)
def logical(l):
    v=np.zeros(128,complex)
    for a,b,c in itertools.product([0,1],repeat=3):
        x=ket(l,a,b,c); v[int(''.join(map(str,x)),2)]+=1
    return v/np.sqrt(8)
P=lambda a: np.diag([1,np.exp(1j*a)])
def kron(*ms):
    out=np.array([[1]],complex)
    for m in ms: out=np.kron(out,m)
    return out
I=np.eye(2)
for alpha in [np.pi/4, np.pi/2, 0.3]:
    U=kron(P(-alpha),P(alpha),I,I,I,I,P(alpha))
    z0,z1=logical(0),logical(1)
    M=np.array([[z.conj()@U@w for w in (z0,z1)] for z in (z0,z1)])
    target=np.diag([1,np.exp(1j*alpha)])
    # best fidelity up to global phase on code space
    print(f"alpha={alpha:.4f}: logical block of Eq.(6) operator =\n",np.round(M,4),
          "\n  leaks out of code space:",np.round(np.linalg.norm(U@z0-(z0.conj()@U@z0)*z0),4),
          " |tr(target^dag M)|/2 =",np.round(abs(np.trace(target.conj().T@M))/2,4))
# phases per ket for |0>_L
v=np.array([-1,1,0,0,0,0,1])
for l in (0,1):
    print("l=",l,"exponents v.x per ket:",[int(v@np.array(ket(l,a,b,c))) for a,b,c in itertools.product([0,1],repeat=3)])
# General: is there ANY real v with v.x = 0 on C and v.x = 1 on 1+C (needed for P(alpha)_L for all alpha)?
rows=[];rhs=[]
for l in (0,1):
    for a,b,c in itertools.product([0,1],repeat=3):
        rows.append(list(ket(l,a,b,c))); rhs.append(l)
A=sp.Matrix(rows); bvec=sp.Matrix(rhs)
print("rank A =",A.rank()," rank [A|b] =",A.row_join(bvec).rank(), "(inconsistent => no real v works)")
