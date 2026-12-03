# Finite-dim model of Lemma 1.3: Y=C^n, E=Y_r=R^{2n}. psi in Y* <-> a in C^n.
# j_{Y*}(i_Y(y))(psi) = Re psi(y);  (j_Y)^dagger(i_E(y))(psi) = i_E(y)(Re psi) = (Re psi)(y).
# mu = ((j_Y)^dagger)^{-1} o j_{Y*} sends i_Y(y) to i_E(y) iff these agree for all psi.
# Also C32: (i_X)^dagger(i_Y(y)) = y for real Y = X^dagger.
import numpy as np
rng = np.random.default_rng(1); err = 0
for _ in range(1000):
    n = rng.integers(1, 5)
    y = rng.normal(size=n)+1j*rng.normal(size=n); a = rng.normal(size=n)+1j*rng.normal(size=n)
    lhs = (a @ y).real
    re_psi = np.concatenate([a.real, -a.imag])        # Re psi as real functional on R^{2n}
    yr = np.concatenate([y.real, y.imag])
    err = max(err, abs(lhs - re_psi @ yr))
    # C32: X=R^m, Y=X^dagger=R^m (coords), i_X(x)(eta)=eta(x); (i_X)^dagger(F)(x)=F(i_X(x))
    m = rng.integers(1, 5); eta = rng.normal(size=m); x = rng.normal(size=m)
    F = lambda g: g @ eta                              # i_Y(eta), g in Y^dagger ~ R^m
    i_X_x = x                                          # functional eta -> eta.x represented by x
    err = max(err, abs(F(i_X_x) - eta @ x))
print("max residual", err)
