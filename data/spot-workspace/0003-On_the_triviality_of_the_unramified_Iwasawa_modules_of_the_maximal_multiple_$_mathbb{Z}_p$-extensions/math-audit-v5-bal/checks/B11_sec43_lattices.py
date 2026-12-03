"""Section 4.3 lattice checks (C81-C87). Gal(k~/k)=Z_p^4, coords (gamma,x,y,z), additive.
sigma: gamma->gamma+a x+b y+c z, x->y, y->z, z->-x; J = sigma^3 (J=-1 on x,y,z)."""
from fractions import Fraction as F
import random, itertools

def val(q, p):
    if q == 0: return 10**9
    n, d, v = q.numerator, q.denominator, 0
    while n % p == 0: n//=p; v+=1
    while d % p == 0: d//=p; v-=1
    return v

def echelon(gens, p):
    rows = [[F(x) for x in g] for g in gens]; out = []
    for col in range(4):
        cand = [r for r in rows if r[col] != 0]
        if not cand: continue
        piv = min(cand, key=lambda r: val(r[col], p)); rows.remove(piv)
        rows = [[r[i] - r[col]/piv[col]*piv[i] for i in range(4)] for r in rows]
        out.append((col, piv))
    return out

def member(v, ech, p):
    v = [F(x) for x in v]
    for col, piv in ech:
        q = v[col]/piv[col]
        if val(q, p) < 0: return False
        v = [v[i]-q*piv[i] for i in range(4)]
    return all(t == 0 for t in v)

def eq(A, B, p):
    ea, eb = echelon(A, p), echelon(B, p)
    return all(member(v, eb, p) for v in A) and all(member(v, ea, p) for v in B)

def sub(A, B, p):
    eb = echelon(B, p); return all(member(v, eb, p) for v in A)

def index_val(A, p):  # p-adic valuation of index (finite-index case), None if infinite
    e = echelon(A, p)
    if len(e) < 4: return None
    return sum(val(piv[c], p) for c, piv in e)

def add(*vs): return [sum(t) for t in zip(*vs)]
def sc(k, v): return [k*t for t in v]
G, X, Y, Z = [1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]

def sigma(v, a, b, c):
    g, x, y, z = v
    return [g, g*a - z, g*b + x, g*c + y]

def run(p, a, b, c):
    m = val(F(a+b), p)
    J = lambda v: sigma(sigma(sigma(v, a, b, c), a, b, c), a, b, c)
    Jg = J(G)
    assert Jg == [1, a-b-c, a+b-c, a+b+c], Jg
    I1, I2, I3 = G, [1,-b-c,a-c,a+b], [1,a-c,a+b,b+c]
    Ib1, Ib2, Ib3 = Jg, [1,a,b,c], [1,-b,-c,a]
    assert sigma(sigma(sigma(sigma(G,a,b,c),a,b,c),a,b,c),a,b,c) == I2
    D1, D2, D3 = [I1, X], [I2, Y], [I3, Z]
    s = a+b; res = {}
    # C81
    res['C81_D1D2'] = eq(D1+D2, [G,X,Y,sc(s,Z)], p)
    res['C81_D1D3'] = eq(D1+D3, [G,X,Z,sc(s,Y)], p)
    # intersection: check claimed subgroup is contained in both, index p^{2m}, and join = all
    PQ = [G,X,sc(s,Y),sc(s,Z)]
    res['C81_int'] = sub(PQ, D1+D2, p) and sub(PQ, D1+D3, p) and index_val(PQ,p)==2*m
    # C82 identity
    res['C82'] = add(G, sc(a-b-c,X), sc(a+b-c, add(Y,sc(-1,Z))), sc(2*s,Z)) == Jg
    # C83
    S1 = [G, X, add(Y,sc(-1,Z)), sc(s,Z)]
    res['C83_deg'] = index_val(S1,p) == m and sub(PQ, S1, p)
    res['C83_Jstable'] = all(member(J(v), echelon(S1,p), p) for v in S1)
    res['C83_Jminus1'] = all(member(add(J(v), v), echelon(S1,p), p) for v in [G,X,Y,Z])
    def totram(I, S):  # inertia surjects on cyclic quotient of order p^m: <S,I> = all
        return index_val(S+[I], p) == 0
    def split(Dg, S): return sub(Dg, S, p)
    res['C83_ram'] = all(totram(I,S1) for I in [I2,Ib2,I3,Ib3]) and split(D1,S1) and split([Ib1,X],S1)
    # C84
    g = add(G, sc(a-c, X))
    S2 = [g, Y, add(X,Z), sc(s,X)]
    S3 = [g, add(X,sc(-1,Y)), Z, sc(s,Y)]
    res['C84_R2'] = index_val(S2,p)==m and all(totram(I,S2) for I in [I1,Ib1,I3,Ib3]) and split(D2,S2) and split([Ib2,Y],S2)
    res['C84_R3'] = index_val(S3,p)==m and all(totram(I,S3) for I in [I1,Ib1,I2,Ib2]) and split(D3,S3) and split([Ib3,Z],S3)
    # C85: intersection of S2,S3
    S = [g, add(X,sc(-1,Y),Z), sc(s,X), sc(s,Y), sc(s,Z)]
    res['C85_int'] = sub(S,S2,p) and sub(S,S3,p) and index_val(S,p)==2*m and index_val(S2+S3,p)==0
    res['C85_R1inL'] = sub(S,S1,p)
    res['C85_Jminus1'] = all(member(add(J(v), v), echelon(S,p), p) for v in [G,X,Y,Z])
    # inertia of p1 in Gal(L'/k) equals Gal(L'/R1) (order p^m) etc.
    res['C85_inertia'] = index_val(S+[I1],p)==m and sub([I1],S1,p) and index_val(S+[I2],p)==m and index_val(S+[I3],p)==m
    # C86
    Skm = S + [add(X,Y)]
    res['C86_deg'] = index_val(Skm,p)==m
    res['C86_totram'] = all(totram(I,Skm) for I in [I1,I2,I3,Ib1,Ib2,Ib3])
    # unramified & split in L'/k_m: Dec group of each prime meets Gal(L'/k_m) trivially:
    # |<S, D>| index m and <S,D,xy> = all  => D ∩ <S,xy> = S
    res['C86_unram_split'] = all(index_val(S+Dg,p)==m and index_val(S+Dg+[add(X,Y)],p)==0
                                 for Dg in [D1,D2,D3,[Ib1,X],[Ib2,Y],[Ib3,Z]])
    # C87
    JgG = add(Jg, G)
    LHS = [g, add(X,sc(-1,Y),Z), add(X,Y)]
    RHS = [JgG, add(X,sc(-1,Y),Z), add(X,Y)]
    res['C87_LHS_eq_RHS'] = eq(LHS, RHS, p)
    res['C87_JgG_in_LHS'] = member(JgG, echelon(LHS,p), p)
    res['C87_LHS_Jstable'] = all(member(J(v), echelon(LHS,p), p) for v in LHS)
    res['C87_RHS_Jstable'] = all(member(J(v), echelon(RHS,p), p) for v in RHS)
    res['C87_RHS_in_Skm'] = sub(RHS, Skm, p)
    res['C87_RHS_Jminus1'] = all(member(add(J(v), v), echelon(RHS,p), p) for v in [G,X,Y,Z])
    res['C87_RHS+S==Skm'] = eq(RHS+S, Skm, p)
    return m, res

random.seed(1)
cases = [(3,1,2,0),(3,1,-1+9,5),(5,2,3,1),(5,1,24,3),(7,3,4,1),(3,2,7,0)]
for _ in range(300):
    p = random.choice([3,5,7,11]); m = random.randint(1,3)
    a = random.randint(-50,50); u = random.choice([k for k in range(1,p*5) if k%p])
    b = u*p**m - a; c = random.randint(-50,50)
    if (a-c) % p == 0: continue
    cases.append((p,a,b,c))
agg = {}
for (p,a,b,c) in cases:
    if (a-c)%p==0 or (a+b)%p or a+b==0: continue
    m, r = run(p,a,b,c)
    for k,v in r.items(): agg.setdefault(k,set()).add(v)
for k,v in agg.items(): print(k, sorted(v))
print('example p=5,a=2,b=3,c=1:', run(5,2,3,1))
# explicit witness for C87
p,a,b,c = 5,2,3,1
print('J(gamma)gamma =', [2, a-b-c, a+b-c, a+b+c], ' needs coefficient of y-direction: -3(a+b)-c =', -3*(a+b)-c, 'vs a+b-c =', a+b-c)
