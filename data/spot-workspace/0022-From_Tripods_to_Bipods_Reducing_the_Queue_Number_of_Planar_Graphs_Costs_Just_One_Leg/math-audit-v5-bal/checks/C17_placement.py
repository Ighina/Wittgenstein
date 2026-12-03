# Lemma 4.1 case 2: t2 at layer l(t1)+1 with x between x(t1),x(t3) need not lie above e_f=(t1,t3).
t1=(0.0,0);t3=(1.0,2)
for x in (0.25,0.5,0.75):
    yline=t1[1]+(t3[1]-t1[1])*(x-t1[0])/(t3[0]-t1[0])
    print(f"x(t2)={x}: e_f height at x = {yline}, t2 height 1 -> above e_f: {1>yline}")
