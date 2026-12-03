# Homomorphisms Z/m -> Z/n (x -> a x) send r-torsion to r-torsion; exhaustive small cases.
bad=0;cnt=0
for m in range(1,13):
  for n in range(1,13):
    for a in range(n):
      if (a*m)%n: continue  # well-defined hom
      for r in range(1,13):
        for t in range(m):
          if (r*t)%m==0:
            cnt+=1
            if (r*(a*t))%n: bad+=1
print("cases",cnt,"violations",bad)
