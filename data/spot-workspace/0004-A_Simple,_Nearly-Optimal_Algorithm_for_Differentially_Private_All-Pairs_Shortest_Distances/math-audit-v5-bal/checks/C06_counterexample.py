from mpmath import mp, mpf, log, power
mp.dps=40
for base in ['e','2']:
    L = (lambda y: log(y)) if base=='e' else (lambda y: log(y,2))
    for (x,n,m) in [(mpf(1)/2, mpf(1)/2, 1),(mpf('0.1'), mpf('0.01'), 2),(mpf(1)/2, mpf(2), 1),(mpf('0.9'),mpf(100),3)]:
        lhs = power(1-x, m/x*L(n)); rhs = power(n,-m)
        print(base, float(x), float(n), m, 'lhs=',mp.nstr(lhs,10),'rhs=',mp.nstr(rhs,10),'holds' if lhs<=rhs else 'FAILS')
