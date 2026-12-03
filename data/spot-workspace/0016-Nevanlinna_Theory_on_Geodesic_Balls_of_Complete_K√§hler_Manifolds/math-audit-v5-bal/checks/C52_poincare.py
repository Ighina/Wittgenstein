# Poincare disc K=-1: E[tau_r] for BM gen. Delta/2 from geodesic ball radius r = 4 log cosh(r/2).
import mpmath as mp
for r in [1,2,5,10,50]:
    Et=4*mp.log(mp.cosh(r/2.)); T=-Et/2
    print(r,'T=-Etau/2=',mp.nstr(T,8),' -r^2=',-r*r,' T/r=',mp.nstr(T/r,6), ' -r^2<=T:',-r*r<=T)
