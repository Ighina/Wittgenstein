# C18: p<=3x, x<=2k => 4p+2(k-1) <= 4(3x)+2k <= 26k ; C19: 2k+4k+26k+8k = 40k
bad=[(p,x,k) for k in range(0,40) for x in range(0,2*k+1) for p in range(0,3*x+1)
     if not (4*p+2*(k-1) <= 12*x+2*k <= 26*k)]
print("C18 violations (k<40):",bad[:5]); print("C19 sum of coefficients:",2+4+26+8)
