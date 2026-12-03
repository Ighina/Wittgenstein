# dim T^{0,1}M for graphs w = G(z) in C^{n+1}: a vector sum a_j d/dzbar_j + c d/dwbar is tangent iff
# sum a_j dG/dzbar_j = 0 (and c is then determined), so dim = n - rank(dG/dzbar).
# Check that the CR-singular set is closed nowhere dense (dimension upper semicontinuous) on two examples.
import sympy as sp, random
z1,z2=sp.symbols('z1 z2'); zb1,zb2=sp.symbols('zb1 zb2')
ex={'Bishop w=|z|^2 (n=1)':([z1],[zb1],z1*zb1),'w=zbar1*z2 (n=2)':([z1,z2],[zb1,zb2],zb1*z2)}
for name,(zs,zbs,G) in ex.items():
    grad=sp.Matrix([[sp.diff(G,b) for b in zbs]])
    sing=sp.solve(list(grad),zs+zbs,dict=True)
    print(name,'dG/dzbar =',list(grad),' rank drops where',sing)
    for _ in range(3):
        vals={}
        for a,b in zip(zs,zbs):
            c=complex(random.gauss(0,1),random.gauss(0,1)); vals[a]=c; vals[b]=c.conjugate()
        r=grad.subs(vals).rank(); print('  random point dim T01 =',len(zs)-r)
