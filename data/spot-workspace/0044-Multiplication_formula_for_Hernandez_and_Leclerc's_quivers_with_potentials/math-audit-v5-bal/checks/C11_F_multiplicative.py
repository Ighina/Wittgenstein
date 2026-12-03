# Sanity check of F_{M1}F_{M2}=F_{M1+M2} on the quiver 1->2 (A2), via point counts over F_p:
# quiver Grassmannians here are polynomial-count, chi = count at q=1 (Lagrange interpolation in p).
import itertools, sympy as sp
from fractions import Fraction
def subspaces(n,k,p):
    seen=set(); out=[]
    for vecs in itertools.product(itertools.product(range(p),repeat=n),repeat=k):
        M=sp.Matrix(vecs) if k else sp.zeros(0,n)
        if k and M.rank(iszerofunc=lambda x: x%p==0)!=k: pass
        # row-reduce mod p
        if k:
            R=sp.Matrix(vecs).applyfunc(lambda x:x%p)
            # rref over GF(p)
            R=rref_mod(R,p)
            if R is None: continue
            key=tuple(R)
        else: key=()
        if key not in seen: seen.add(key); out.append(key)
    return out
def rref_mod(M,p):
    M=[list(r) for r in M.tolist()]; rows=len(M); cols=len(M[0]); r=0
    for c in range(cols):
        piv=next((i for i in range(r,rows) if M[i][c]%p),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],-1,p); M[r]=[x*inv%p for x in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    if r<rows: return None
    return tuple(tuple(x) for x in M)
def span(basis,n,p):
    S=set()
    for coeffs in itertools.product(range(p),repeat=len(basis)):
        S.add(tuple(sum(c*b[j] for c,b in zip(coeffs,basis))%p for j in range(n)))
    return S
def count(rep,e,p):
    (d1,d2),A=rep   # A: d2 x d1 matrix (map V1->V2)
    cnt=0
    for U1 in subspaces(d1,e[0],p):
        img=[tuple(sum(A[i][j]*u[j] for j in range(d1))%p for i in range(d2)) for u in U1]
        for U2 in subspaces(d2,e[1],p):
            S=span(U2,d2,p) if e[1] else {tuple([0]*d2)}
            if all(v in S for v in img): cnt+=1
    return cnt
def chi(rep,e):
    ps=[2,3,5]; vals=[count(rep,e,p) for p in ps]
    q=sp.Symbol('q'); poly=sp.interpolate(list(zip(ps,vals)),q); return poly.subs(q,1)
def F(rep):
    v1,v2=sp.symbols('v1 v2'); (d1,d2),_=rep
    return sp.expand(sum(chi(rep,(a,b))*v1**a*v2**b for a in range(d1+1) for b in range(d2+1)))
def dsum(r1,r2):
    (a1,a2),A=r1; (b1,b2),B=r2
    M=[[0]*(a1+b1) for _ in range(a2+b2)]
    for i in range(a2):
        for j in range(a1): M[i][j]=A[i][j]
    for i in range(b2):
        for j in range(b1): M[a2+i][a1+j]=B[i][j]
    return ((a1+b1,a2+b2),M)
S1=((1,0),[]); S2=((0,1),[[]]); P1=((1,1),[[1]])
S2=((0,1),[[ ]]) ; S2=((0,1),[[]][:1]) 
S2=((0,1),[[]])
reps={'S1':S1,'S2':((0,1),[[]]),'P1':P1}
ok=True
for (n1,r1),(n2,r2) in itertools.combinations_with_replacement(reps.items(),2):
    lhs=sp.expand(F(r1)*F(r2)); rhs=F(dsum(r1,r2)); ok&=(sp.simplify(lhs-rhs)==0)
    print(n1,n2,":",lhs,"|",rhs)
print("all equal:",ok)
