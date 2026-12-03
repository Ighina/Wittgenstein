import sympy as sp, itertools
a,b,c=sp.symbols('a b c')
# C56
d1=sp.Matrix([[a,c],[-b-c,a+b]]).det(); d2=sp.Matrix([[b,c],[a-c,a+b]]).det()
print("C56 det1 - claim:",sp.expand(d1-((a**2+b*c)+(c**2+a*b))))
print("C56 det2 - claim:",sp.expand(d2-((b**2-a*c)+(c**2+a*b))))
# C57
K=(a+b+c)**3+(a+b-c)**3
print("C57:",sp.expand(K-2*(a+b)*((a+b)**2+3*c**2)))
# C59
M=sp.Matrix([[a+b-c,0,-a-b-c],[a+b+c,a+b-c,0],[0,a+b+c,-a-b+c]])
print("C59 -det - K:",sp.expand(-M.det()-K))
# C60: Lambda^2 Z_p^4, basis order g,x,y,z ; target basis [g,x],[g,y],[g,z],[x,y],[y,z],[z,x]
def wedge(u,v):
    w=lambda i,j:u[i]*v[j]-u[j]*v[i]
    return [w(0,1),w(0,2),w(0,3),w(1,2),w(2,3),w(3,1)]
g=lambda *t: list(t)
gens={ # (inertia gen, other gen) from Lemma 4.1.4
 'D1':(g(1,0,0,0),g(0,1,0,0)),
 'D2bar':(g(1,a,b,c),g(0,0,1,0)),
 'D3':(g(1,a-c,a+b,b+c),g(0,0,0,1)),
 'D1bar':(g(1,a-b-c,a+b-c,a+b+c),g(0,-1,0,0)),
 'D2':(g(1,-b-c,a-c,a+b),g(0,0,-1,0)),
 'D3bar':(g(1,-b,-c,a),g(0,0,0,-1))}
rows=[[sp.expand(t) for t in wedge(*gens[k])] for k in ['D1','D2bar','D3','D1bar','D2','D3bar']]
Kp=sp.Matrix([[1,0,0,0,0,0],[0,1,a,-c,0,0],[0,0,1,0,a+b,c-a],[-1,0,0,a+b-c,0,-a-b-c],[0,-1,0,b+c,a+b,0],[0,0,-1,0,c,-b]])
for i,r in enumerate(rows): print("row",i+1,"computed",r,"paper",list(Kp.row(i)), "OK" if sp.Matrix([r])==Kp.row(i) else "MISMATCH")
Kc=sp.Matrix(rows)
print("det computed K':",sp.factor(Kc.det()), " det paper K':",sp.factor(Kp.det()))
red=sp.Matrix([[1,0,0,0,0,0],[0,1,a,-c,0,0],[0,0,1,0,a+b,c-a],[0,0,0,a+b-c,0,-a-b-c],[0,0,0,a+b+c,a+b-c,0],[0,0,0,0,a+b+c,-a-b+c]])
Rc=Kc.copy(); Rc[3,:]=Kc[3,:]+Kc[0,:]; Rc[4,:]=Kc[4,:]+Kc[1,:]; Rc[5,:]=Kc[5,:]+Kc[2,:]
print("computed reduced rows 4-6:",Rc[3:,:].tolist()); print("paper reduced rows 4-6:",red[3:,:].tolist())
Rp=Kp.copy(); Rp[4,:]=Kp[4,:]+Kp[1,:]; print("paper K' row5+row2:",list(Rp.row(4)))
# C61
print("C61 j1-j2:",sp.expand((a+b+c)-(-a-b+c)))
# C63
A=sp.Matrix([[a,b,c],[-c,a,b],[-b,-c,a]])
print("C63 detA - |A|:",sp.expand(A.det()-(a-b+c)*((a**2+b*c)+(b**2-a*c)+(c**2+a*b))))
# C64 (i),(ii) exhaustive mod p
for p in [3,5,7,11,13]:
    bad=[]
    for x,y,z in itertools.product(range(p),repeat=3):
        Kv=2*(x+y)*((x+y)**2+3*z*z)%p
        if (x+y)%p==0: continue
        s=[(x*x+y*z)%p,(y*y-x*z)%p,(z*z+x*y)%p]
        dimle1=not(all(t==0 for t in s))
        e0=(x-y+z)%p!=0
        if dimle1 and not e0 and Kv==0: bad.append(('i',x,y,z))
        if e0 and (s[0]+s[2])%p==0 and (s[1]+s[2])%p==0 and Kv==0: bad.append(('ii',x,y,z))
    print("C64 p=",p,"failures:",bad[:5])
cc=b-a; print("C64 (i) |K| at c=b-a:",sp.factor(K.subs(c,cc)), "; a^2+bc etc:",[sp.expand(t.subs(c,cc)) for t in [a**2+b*c,b**2-a*c,c**2+a*b]])
