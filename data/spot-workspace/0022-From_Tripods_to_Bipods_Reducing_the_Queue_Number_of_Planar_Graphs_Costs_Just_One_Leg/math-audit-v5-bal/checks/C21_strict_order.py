# Claim 4.5: strict order v_i(f) < v_i(f') fails for two faces sharing edge (v1,v2).
from itertools import combinations
from fractions import Fraction as F
P={'t1':(F(0),0),'t2':(F(1,5),1),'t3':(F(1),2),'s3':(F(1,10),2)}
E=[('t1','t2'),('t2','t3'),('t1','t3'),('t1','s3'),('t2','s3')]
def orient(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def cross(e,g):
    if set(e)&set(g): return False
    a,b=P[e[0]],P[e[1]];c,d=P[g[0]],P[g[1]]
    return orient(a,b,c)*orient(a,b,d)<0 and orient(c,d,a)*orient(c,d,b)<0
print("crossings:",[ (e,g) for e,g in combinations(E,2) if cross(e,g)])
# base face g=(t1,t2,t3) e_o=(t1,t3) lower envelope; t2 above line t1t3?
print("t2 above t1t3:", orient(P['t1'],P['t3'],P['t2'])>0)
# f attached on upper-envelope edge (t1,t2), case 1: s3 at layer l(t2)+1, x between x(t1),x(t2)
order=sorted(P,key=lambda v:(P[v][1],P[v][0]))
print("prec_C:",order)
vg=['t1','t2','t3']; vf=['t1','t2','s3']
for i in range(3):
    a,b=vg[i],vf[i]; print(f"v_{i+1}(g)={a} v_{i+1}(f)={b} strictly ordered either way: {a!=b}")
