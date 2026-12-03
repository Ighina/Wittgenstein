import sympy as sp
s,z,t=sp.symbols('s z t')
for k in [1,2,3,5]:
    h=sp.Function('h'); 
    # pull back h(t,z) dt under t=s^k: coefficient of ds
    T=s**k
    coeff=sp.diff(T,s)  # dt -> k s^(k-1) ds
    print('k',k,'dt->',sp.simplify(coeff),'ds ; dt/t ->',sp.simplify(coeff/T),'ds')
    # h = g/t with g = g0(z)+t*g1 ; f^*(h dt) = k*g(s^k)/s ds
    g0,g1=sp.symbols('g0 g1')
    hh=(g0+t*g1)/t
    pb=sp.simplify(hh.subs(t,T)*coeff)
    print('   f^*(h dt) coeff =',sp.expand(pb),' -> holomorphic iff g0=0')
    # h t = h(s^k) s^k check
    print('   h(t)t at t=s^k equals h(s^k)s^k:', sp.simplify((hh*t).subs(t,T)-hh.subs(t,T)*T)==0)
