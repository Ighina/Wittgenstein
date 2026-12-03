# Exhaustive check on finite K (C(K,R) = R^n with sup norm) of the Remark 3 argument:
# every surjective isometry J f = u*(f o tau), u in {+-1}^n, tau a permutation.
# Test: (a) |1/sqrt2 + u/sqrt2|<=1 forces u = -1; (b) no such J has J^2 = -I with
# sI+tJ isometric for all s^2+t^2=1 (sampled thetas, all sign vectors f in {-1,0,1}^n).
import itertools, math
import numpy as np
def J_apply(u,tau,f): return np.array([u[k]*f[tau[k]] for k in range(len(f))],float)
for n in range(1,5):
    found_sq=0; found_full=0
    for tau in itertools.permutations(range(n)):
        for u in itertools.product([1,-1],repeat=n):
            # (a)
            ok_a = all(abs((1+uk)/math.sqrt(2))<=1+1e-12 for uk in u)
            assert ok_a == all(uk==-1 for uk in u)
            # J^2 = -I ?
            sq = all(np.allclose(J_apply(u,tau,J_apply(u,tau,e)),-e) for e in np.eye(n))
            if not sq: continue
            found_sq+=1
            iso=True
            for th in np.linspace(0,2*math.pi,73):
                s,t=math.cos(th),math.sin(th)
                for f in itertools.product([-1,0,1],repeat=n):
                    f=np.array(f,float); g=s*f+t*J_apply(u,tau,f)
                    if abs(np.max(np.abs(g))-np.max(np.abs(f)))>1e-9: iso=False;break
                if not iso: break
            found_full+=iso
    print(f"n={n}: J with J^2=-I: {found_sq}; of these with sI+tJ isometric: {found_full}")
# empty K: u*(u o tau) = -1 holds vacuously -> need K nonempty
