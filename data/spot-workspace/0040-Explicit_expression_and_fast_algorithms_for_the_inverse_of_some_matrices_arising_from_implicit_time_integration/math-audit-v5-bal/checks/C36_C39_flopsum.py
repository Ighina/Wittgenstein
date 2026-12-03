import sympy as sp
n=sp.symbols('n')
G_lit=(n+1)**2; G_off=n**2+n
W=3*n**2+7*n; Wt=n**2+n
alg32_lit=sp.expand(G_lit+(2*n**2+4*n)+Wt+W); alg32_off=sp.expand(G_off+(2*n**2+4*n)+Wt+W)
alg33_lit=sp.expand(G_lit+2*n**2+Wt+W); alg33_off=sp.expand(G_off+2*n**2+Wt+W)
print("Alg3.2 sum, G=(n+1)^2:",alg32_lit," G=n^2+n:",alg32_off," paper: 7n^2+15n")
print("Alg3.3 sum, G=(n+1)^2:",alg33_lit," G=n^2+n:",alg33_off," paper: 7n^2+9n")
print("paper diff 3.2-3.3:",sp.expand((7*n**2+15*n)-(7*n**2+9*n)),"  stage diff:",sp.expand((2*n**2+4*n)-2*n**2))
for G,name in [(G_lit,'lit'),(G_off,'off')]:
    print(name,"solve sum32==7n^2+15n:",sp.solve(sp.Eq(sp.expand(G+(2*n**2+4*n)+Wt+W),7*n**2+15*n),n))
