from fractions import Fraction as F
# 1 ppmv CO2: atmosphere 5.1480e18 kg, 28.97 g/mol -> 1.777e20 mol; CO2 44.01 g/mol
mol_air = 5.148e18*1e3/28.97
pg_per_ppmv = mol_air*1e-6*44.01/1e15
print("physical Pg CO2 per ppmv:", round(pg_per_ppmv,3))
# paper's implied ratios
for pg,ppm,lab in [(8,1.03,'logistics l222'),(10,1.28,'fossil l224'),(3,0.38,'food C14 l230'),(32.7,4.19,'anthro l218'),(0.327,0.042,'UK C18 l30')]:
    print(lab, "implied Pg/ppmv =", round(pg/ppm,3), " pg/7.81 =", round(pg/pg_per_ppmv,4))
print("C18: 0.327/32.7 =", 0.327/32.7*100, "%;  0.327/760 =", round(0.327/760*100,4), "%")
