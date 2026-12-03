from sympy import Rational as R, symbols, simplify
k,l=symbols('k l')
print("3l:", simplify(R(7,3)*l - R(7,9)*(3*l)))
print("3l+1:", simplify(1+R(7,3)*l - (7*(3*l+1)+2)/R(9)))
print("3l+2:", simplify(2+R(7,3)*l - (7*(3*l+2)+4)/R(9)))
print("k=100 (l=33, k=3l+1):", (7*100+2)/R(9), "; 1+7*33/3 =", 1+R(7*33,3))
print("7/9 =", float(R(7,9)), " 2.372/3 =", 2.372/3, " k - 7k/9 =", simplify(k-R(7,9)*k))
