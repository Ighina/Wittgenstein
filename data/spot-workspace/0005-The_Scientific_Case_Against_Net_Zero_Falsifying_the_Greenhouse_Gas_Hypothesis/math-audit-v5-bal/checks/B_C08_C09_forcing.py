import math
for lam in (0.4,0.5):
    for C in (800,1000):
        print(f"lam={lam} C0=400 Ct={C}: ln -> {lam*5.35*math.log(C/400):.4f}  log10 -> {lam*5.35*math.log10(C/400):.4f}")
print("doubling forcing ln:",5.35*math.log(2)," log10:",5.35*math.log10(2))
# unboundedness: smallest C with dT>0.81 (lam=0.5, log10)
C=400*10**(0.81/(0.5*5.35)); print("log10, lam=.5: dT exceeds 0.81 for Ct >",round(C,1))
C=400*math.exp(0.81/(0.5*5.35)); print("ln, lam=.5: dT exceeds 0.81 for Ct >",round(C,1))
