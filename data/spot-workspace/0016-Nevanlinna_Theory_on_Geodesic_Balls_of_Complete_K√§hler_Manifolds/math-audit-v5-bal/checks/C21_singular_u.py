from mpmath import mp, quad, log, exp, pi, mpc, fabs
mp.dps=30
# D = unit disc, o = 0, Euclidean metric (h=1/2), u = log|z-c|, c in D\{0}: polar singularity at c, u(o)=log|c| finite
for c in [mpc(0.5,0), mpc(0.3,0.4), mpc(-0.9,0.1)]:
    lhs = quad(lambda t: log(fabs(exp(1j*t)-c)),[0,2*pi])/(2*pi) - log(fabs(c))
    g_c = log(1/fabs(c))/pi                 # Green fn of Delta/2 at c
    dist_rhs = 0.5*g_c*2*pi                   # 1/2 <g, Delta u>, Delta u = 2 pi delta_c
    pointwise_rhs = 0                         # Delta u = 0 off c; BM a.s. never hits c
    print(c, "LHS=",mp.nstr(lhs,12)," distributional RHS=",mp.nstr(dist_rhs,12)," pointwise (Ito) RHS=",pointwise_rhs)
