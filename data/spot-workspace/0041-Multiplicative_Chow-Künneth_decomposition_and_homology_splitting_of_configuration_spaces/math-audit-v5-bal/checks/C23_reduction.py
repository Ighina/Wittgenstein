# Theorem 3.8 reduction: H^1(M2,V_l) = ker(Gysin H^0(A11)(-1) -> H^2(A2)), with H^1(A2,V_l)=0 (l != 0)
# Domain nonzero iff a=b even (Prop 3.5); Gysin nonzero iff a=b even and s_{a+b+4}>0 ([Pet16]).
def s(k):  # dim cusp forms SL2(Z), weight k
    if k<0 or k%2: return 0
    if k%12==2: return max(k//12-1,0)
    return k//12 if k>=4 else 0
assert [s(k) for k in (12,14,16,18,20,22,24,26)]==[1,0,1,1,1,1,2,1]
hits=[]
for a in range(0,400):
    for b in range(0,a+1):
        if (a+b)%2 or (a,b)==(0,0): continue
        dom = (a==b and a%2==0)
        if dom and s(a+b+4)==0: hits.append((a,b,f"Q(-{1+b})"))
print("nonzero H^1(M2,V_l), l even nonzero, a<400:",hits)
# twist check Prop 3.5: H^1(U_{a-b,0}(-b)) Eisenstein part Q(-1-(a-b))(-b)
import itertools
assert all(-1-(a-b)-b==-1-a for a in range(50) for b in range(a+1))
print("lambda=0 sanity: formula C21 gives H^2(A2,Q)= Q^s_4 =",s(4),"copies, but H^2(A2,Q)=Q(-1) classically")
