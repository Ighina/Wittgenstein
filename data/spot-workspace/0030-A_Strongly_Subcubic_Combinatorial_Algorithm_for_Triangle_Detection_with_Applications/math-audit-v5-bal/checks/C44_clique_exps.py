from sympy import Rational as R
print("K6: (m)^(7/3) with m<=n^2 -> n^", 2*R(7,3), float(2*R(7,3)))
print("K9 (k=9,l=3): n^", R(7*9,9), "; triangles O(m^(3/2)) -> m^", R(3,2)*R(7,3))
print("K10 (k=3*3+1): n^", R(7*10+2,9))
# K10 in m: sum_v (m_v)^(7/2) <= (max m_v)^(5/2) * sum_v m_v, sum_v m_v = 3*#tri = O(m^(3/2)), max m_v <= m
print("K10 via per-vertex K9 in N(v): m^", R(5,2)+R(3,2))
print("2*omega/(omega+1) =", 2*2.372/3.372, " 2*omega =",2*2.372)
