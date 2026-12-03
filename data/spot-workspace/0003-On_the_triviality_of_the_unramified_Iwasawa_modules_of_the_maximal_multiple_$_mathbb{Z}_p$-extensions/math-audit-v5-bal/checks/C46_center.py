# Enumerate the groups of Lemma 4.1.1 from their presentations (coset enumeration), check |sigma| and Z(G).
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup
def perm_group(G):
    P,T=G._to_perm_group()
    return P,T
def report(name,G,sigma_word):
    P,T=perm_group(G)
    s=T(sigma_word)
    Z=P.center()
    s3=s**3
    zel=set(Z.elements)
    print(f"{name}: |G|={P.order()} |sigma|={s.order()} |Z|={Z.order()} Z==<sigma^3>: {zel=={s3, s3**2}}")
F,s=free_group('s')
report("(i) Z/6",FpGroup(F,[s**6]),s)
F,s,t=free_group('s t')
report("(ii) D12",FpGroup(F,[s**6,t**2,t*s*t**-1*s]),s)
F,a,b,c,x=free_group('a b c x')
rel=[a**2,b**2,c**2,x**3,a*b*a**-1*b**-1,b*c*b**-1*c**-1,c*a*c**-1*a**-1,
     a*x*(x*c)**-1,b*x*(x*a)**-1,c*x*(x*b)**-1]
report("(iii)",FpGroup(F,rel),a*b*c*x)
F,a,b,c,x,y=free_group('a b c x y')
rel=[a**2,b**2,c**2,x**3,y**2,a*b*a**-1*b**-1,b*c*b**-1*c**-1,c*a*c**-1*a**-1,
     a*x*(x*c)**-1,b*x*(x*a)**-1,c*x*(x*b)**-1,
     y*a*(b*y)**-1,y*b*(a*y)**-1,y*c*(c*y)**-1,y*x*(x**2*y)**-1]
report("(iv)",FpGroup(F,rel),a*b*c*x)
