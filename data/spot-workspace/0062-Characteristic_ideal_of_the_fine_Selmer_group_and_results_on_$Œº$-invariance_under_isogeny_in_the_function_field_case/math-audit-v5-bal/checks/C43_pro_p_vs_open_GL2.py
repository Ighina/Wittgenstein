# Any open subgroup G of GL2(Z_l) contains U_n = 1 + l^n M_2(Z_l) for some n.
# Image of U_n in GL2(Z/l^{n+1}) is the kernel of reduction GL2(Z/l^{n+1}) -> GL2(Z/l^n),
# a finite quotient of the closed subgroup U_n of order l^4.  A pro-p group (p != l)
# has only finite quotients of p-power order, and closed subgroups of pro-p groups are pro-p,
# so G cannot be pro-p.  We verify the kernel order by brute force for small l, n.
import itertools
def kernel_order(l, n):
    m = l**(n+1); cnt = 0
    for a,b,c,d in itertools.product(range(m), repeat=4):
        if (a*d-b*c) % l == 0: continue
        if (a-1) % l**n == 0 and b % l**n == 0 and c % l**n == 0 and (d-1) % l**n == 0:
            cnt += 1
    return cnt
for l, n in [(2,1),(3,1),(5,1)]:
    k = kernel_order(l, n)
    print(f"l={l}, n={n}: |ker(GL2(Z/l^{n+1})->GL2(Z/l^{n}))| = {k} = l^4? {k == l**4}")
# Also: G surjects onto Gal(K_cyc/K) ~ Z_l (K_cyc subset K_inf, l.658), whose finite quotients Z/l^k are not p-groups.
