k=2.13*44.01/12.011  # Pg CO2 per ppmv
print("Pg CO2 per ppmv:",round(k,4))
print("C10 Ea% =",32.7*100/760)
print("C11 0.043*420 =",0.043*420," 32.7/k =",32.7/k," implied k from 32.7/4.19:",32.7/4.19)
print("C12 8/32.7 =",8/32.7," 8/760 =",8/760," 8/k ppmv =",8/k," 8/7.8=",8/7.8)
stock=420*k; print("C12 atmospheric stock Pg CO2 =",round(stock,1)," 8 Pg as % of stock =",100*8/stock," 1.03/420 % =",100*1.03/420)
print("C13 10/k =",10/k," 10/7.8 =",10/7.8)
print("C23 tau = stock/Er =",stock/760," ; with 829 PgC/ (760*12/44 PgC)",829/(760*12.011/44.01))
print("C24 0.11*420 =",0.11*420," 46.84/420 =",46.84/420," 46.84 vs 18 ratio",46.84/18)
