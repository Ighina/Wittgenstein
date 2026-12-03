# Counterexample to Theorem 3.2 / (3.16) / (3.17) for arbitrary A-modules.
# Type A2 simply-laced: b_ii=2, b_12=b_21=-1. Gamma~ arrows (i,r)->(j,r+b_ij).
import sympy as sp
b={(1,1):2,(2,2):2,(1,2):-1,(2,1):-1}
Vm=[(i,r) for i in (1,2) for r in range(-8,0)]   # V^- = psi^{-1}(W^-): r+1<=0
arrows=[(u,(j,u[1]+b[(u[0],j)])) for u in Vm for j in (1,2) if (j,u[1]+b[(u[0],j)]) in Vm]
x,y=(1,-1),(2,-2)
print("arrow x->y:", (x,y) in arrows, " arrow y->x:", (y,x) in arrows)
two_cycles=[(a,c) for (a,c) in arrows if (c,a) in arrows]
print("2-cycles in Gamma^-:", two_cycles)
# Ext^1 between simples = number of arrows (relations = cyclic derivatives, length>=2 paths)
ext_xy = sum(1 for a in arrows if a==(x,y))  # Ext^1(S_x,S_y): 0->S_y->Y->S_x->0 needs arrow x->y
ext_yx = sum(1 for a in arrows if a==(y,x))
print("dim Ext^1(M1=S_x,M2=S_y) =",ext_xy," dim Ext^1(M2,M1) =",ext_yx)
vx,vy=sp.symbols('v_x v_y')
# Y: k at x and y, map x->y nonzero. Submodules (closed under arrow): 0, S_y, Y.  (S_x not closed)
F_Sx=1+vx; F_Sy=1+vy; F_Y=1+vy+vx*vy
chiPE12=1  # P^0 point
LHS=chiPE12*F_Sx*F_Sy
RHS=1*F_Y + 0  # PExt(M1,M2)_Y = point; PExt(M2,M1) empty
print("LHS =",sp.expand(LHS)," RHS =",sp.expand(RHS)," LHS-RHS =",sp.expand(LHS-RHS))
# (3.14) check: L1 u L2 = {eta} x Gr(S_x) x Gr(S_y); Im q_eta from submodules of Y
pairs={(t,w) for t in (0,1) for w in (0,1)}   # dims of T' in S_x, W' in S_y
subY=[(0,0),(0,1),(1,1)]  # (dim T', dim W') of V'/V'∩W, V'∩W for 0,S_y,Y
L1=set(subY); L2=pairs-L1
print("L1 =",sorted(L1)," L2 =",sorted(L2)," chi(L2) =",len(L2)," chi(C)<=chi(EF(M2,M1)-stuff)=0 since PE(M2,M1)=empty")
# (3.17) with dim Ext^1(M1,M2)=1: Y2=Y, Y1 has no nonsplit realisation; even split Y1 fails
print("(3.17) with Y1 split:", sp.expand(F_Sx*F_Sy-(F_Sx*F_Sy+F_Y)), "!= 0")
print("(3.17) with Y1 absent:", sp.expand(F_Sx*F_Sy-F_Y), "!= 0")
