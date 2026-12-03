print("C19: 1.4tn-1.1tn =", round(1.4-1.1,3), "tn GBP; 385.2/321 =", 385.2/321)
for hh in (26e6, 28e6, 28.4e6, 30e6):
    for yrs in (26, 29):
        inv = 40e9*yrs/hh
        print(f"C20 hh={hh/1e6:.1f}m yrs={yrs}: 78k+58k={136000}, invest/hh={inv:,.0f}, +gross 1.4tn/hh={1.4e12/hh:,.0f}, max total={136000+inv+1.4e12/hh:,.0f}")
