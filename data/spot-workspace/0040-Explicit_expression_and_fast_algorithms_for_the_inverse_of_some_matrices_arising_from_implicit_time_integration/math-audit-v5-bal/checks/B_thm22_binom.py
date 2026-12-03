# Checks C08-C15: Theorem 2.2 product & binomial forms, (2.8)/(2.9), Cor 2.3, HV, sum formula.
import sympy as sp, random, itertools
from sympy import Rational as R

def esym(vals, m):
    if m < 0 or m > len(vals): return 0
    return sum((sp.prod(s) for s in itertools.combinations(vals, m)), sp.Integer(0))

def W_true(c):
    n = len(c)-1
    V = sp.Matrix(n+1, n+1, lambda k, j: c[j]**k)
    H = sp.Matrix(n+1, n+1, lambda i, j: i if i == j+1 else 0)
    return V, H, V.inv()*H*V

def psi(c, i): return sp.prod([c[i]-c[k] for k in range(len(c)) if k != i])

def gbinom(c, i):  # paper's definition: (2.8) for 0<i<n, (2.9) for i=0,n
    n = len(c)-1
    P = sp.prod([c[n]-c[k] for k in range(n)])
    if i == n: return sp.Integer(1)
    if i == 0: return (-1)**n*P/sp.prod([c[n-k]-c[0] for k in range(n)])
    return P/((-1)**(n-i)*psi(c, i))

def gbinom_forms(c, i):  # three expressions in (2.8)
    n = len(c)-1
    P = sp.prod([c[n]-c[k] for k in range(n)])
    f1 = P/(sp.prod([c[i]-c[k] for k in range(i)])*sp.prod([c[k]-c[i] for k in range(n, i, -1)]))
    f2 = P/(sp.prod([c[i]-c[k] for k in range(i)])*sp.prod([c[n-k]-c[i] for k in range(n-i)]))
    f3 = P/((-1)**(n-i)*psi(c, i))
    return f1, f2, f3

random.seed(1)
bad11 = []; ok = True
for n in range(1, 6):
    for trial in range(3):
        c = random.sample(range(-20, 21), n+1) if trial else list(range(n+1))
        c = [sp.Integer(x) for x in c]
        V, H, W = W_true(c)
        HV = H*V
        Vi = V.inv()
        for i in range(n+1):
            if 0 < i < n:
                f1, f2, f3 = gbinom_forms(c, i)
                assert sp.simplify(f1-f2) == 0 and sp.simplify(f2-f3) == 0, ("C08", c, i)
            for j in range(n+1):
                assert HV[i, j] == (i*c[j]**(i-1) if i > 0 else 0), ("C12", c, i, j)
                others = [c[k] for k in range(n+1) if k != i]
                vinv = (-1)**(n-j)*esym(others, n-j)/psi(c, i)
                assert sp.simplify(Vi[i, j]-vinv) == 0, ("(2.3)", c, i, j)
                s13 = sum(((-1)**(n-k)*k*c[j]**(k-1)*esym(others, n-k) if k > 0 else 0) for k in range(n+1))/psi(c, i)
                assert sp.simplify(W[i, j]-s13) == 0, ("C13", c, i, j)
                if i != j:
                    prod_form = psi(c, j)/((c[j]-c[i])*psi(c, i))
                    assert sp.simplify(W[i, j]-prod_form) == 0, ("C10 offdiag", c, i, j)
                    binform = sp.Integer(-1)**abs(j-i)*gbinom(c, i)/((c[j]-c[i])*gbinom(c, j))
                    if sp.simplify(W[i, j]-binform) != 0:
                        bad11.append((n, tuple(c), i, j, W[i, j], binform))
                else:
                    assert sp.simplify(W[i, i]-sum(1/(c[i]-c[k]) for k in range(n+1) if k != i)) == 0, ("C10 diag", c, i)
            if c == list(range(n+1)):
                for j in range(n+1):
                    if i == j:
                        cor = sum(R(1, p) for p in range(1, i+1)) - sum(R(1, p) for p in range(1, n-i+1))
                    else:
                        cor = R((-1)**(j-i), j-i)*sp.binomial(n, i)/sp.binomial(n, j)
                    assert W[i, j] == cor, ("C15/C14", n, i, j)
print("C08 three forms agree; C12 HV; (2.3); C13 sum; C10 product form; C14/C15 Cor 2.3: all OK")
print("C11 binomial-form failures:", len(bad11))
for b in bad11[:6]: print("  n=%d c=%s i=%d j=%d W_true=%s binom_form=%s" % b)
print("pattern (n odd and exactly one of i,j is 0):", all(b[0] % 2 == 1 and ((b[2] == 0) != (b[3] == 0)) for b in bad11))
# C09: c_k = k specialization
for n in range(1, 6):
    c = [sp.Integer(k) for k in range(n+1)]
    print("n=%d gbinom(c_n,c_0)=%s binom(n,0)=1; 0<i<n match: %s" % (n, gbinom(c, 0), all(gbinom(c, i) == sp.binomial(n, i) for i in range(1, n))))
# (2.8) extended to i=0 (no (2.9)): would equal binom(n,0)=1
c = [sp.Integer(k) for k in range(4)]; n = 3
print("(2.8) formula at i=0, n=3:", sp.prod([c[n]-c[k] for k in range(n)])/((-1)**n*psi(c, 0)))
