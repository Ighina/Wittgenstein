# Explicit approximately attached disc through (0,0,1/2) for X' of eq. (10).
# phi3(z) = (1 + tanh(c*L(-z^2)))/2, L(u) = log((1+u)/(1-u)); boundary values within O(c) of [0,1]
# k(z) = exp(a/2 + i a/pi * L(z)), a = log 2: |k| = 1 on upper arc, 2 on lower arc
# phi = (z*k*phi3, z*phi3, phi3); phi(0) = (0,0,1/2).  Family phi_t = t*phi (X' is invariant under t in [0,1]).
import numpy as np
L = lambda u: np.log((1+u)/(1-u))
def dist_to_Xp(z1, z2, z3):
    # upper bound on distance to X': try slices s on a fine grid, best point in A_s and B_s
    s = np.clip(np.linspace(-0.05, 1.05, 2201), 0, 1)
    best = np.inf
    for piece in ("A", "B"):
        r1 = s if piece == "A" else 2*s
        # nearest z1' with |z1'| = r1
        d1 = np.abs(np.abs(z1) - r1)
        # nearest z2' with |z2'| = s and Im >= 0 (A) or <= 0 (B)
        ang = np.angle(z2)
        if piece == "A":
            ang_c = np.clip(ang, 0, np.pi) if ang >= -np.pi/2 else np.pi
        else:
            ang_c = np.clip(ang, -np.pi, 0) if ang <= np.pi/2 else -np.pi
            if ang > np.pi/2: ang_c = np.pi  # -pi == pi
        z2p = s*np.exp(1j*ang_c)
        d2 = np.abs(z2 - z2p)
        d3 = np.abs(z3 - s)
        best = min(best, np.min(np.sqrt(d1**2 + d2**2 + d3**2)))
    return best
a = np.log(2)
for c in [0.05, 0.02, 0.01, 0.005]:
    th = np.linspace(0, 2*np.pi, 4001)[1:-1]
    th = th[np.abs(np.sin(th)) > 1e-9]
    z = np.exp(1j*th)*(1-1e-12)
    phi3 = (1 + np.tanh(c*L(-z**2)))/2
    k = np.exp(a/2 + 1j*a/np.pi*L(z))
    pts = zip(z*k*phi3, z*phi3, phi3)
    m = max(dist_to_Xp(*p) for p in pts)
    z0 = 0j
    c0 = ((z0*np.exp(a/2)*0.5), z0*0.5, (1+np.tanh(c*L(-z0**2)))/2)
    print(f"c={c}: max boundary distance to X' = {m:.4f}; phi(0) = {c0}")

# dense check near the switch points zeta = +-1 and +-i, and interior bound |k| <= 2
c = 0.01
for th0 in [0, np.pi, np.pi/2, -np.pi/2]:
    for e in [1e-2, 1e-4, 1e-6, 1e-9]:
        for sgn in [1, -1]:
            z = np.exp(1j*(th0 + sgn*e))
            phi3 = (1 + np.tanh(c*L(-z**2)))/2
            k = np.exp(a/2 + 1j*a/np.pi*L(z))
            d = dist_to_Xp(z*k*phi3, z*phi3, phi3)
            assert d < 0.012, (th0, e, sgn, d)
r = np.random.default_rng(0).uniform(0, 1, 20000)*np.exp(2j*np.pi*np.random.default_rng(1).uniform(0, 1, 20000))
print("near-switch checks passed; max |k| inside disc =", np.max(np.abs(np.exp(a/2 + 1j*a/np.pi*L(r)))))
