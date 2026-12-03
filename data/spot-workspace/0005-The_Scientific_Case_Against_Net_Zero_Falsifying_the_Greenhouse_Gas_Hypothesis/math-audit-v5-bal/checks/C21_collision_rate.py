import math
k=1.380649e-23; amu=1.66054e-27
P=101325
for T in (273.15, 288.15, 298.15):
  for d in (3.64e-10, 3.7e-10):
    n=P/(k*T); m=28.97*amu
    vbar=math.sqrt(8*k*T/(math.pi*m)); sigma=math.pi*d*d
    z=math.sqrt(2)*n*sigma*vbar
    print(f"T={T} d={d:.2e}: n={n:.3e} m^-3, z={z:.3e} /s, Z=n z/2={n*z/2:.3e} m^-3 s^-1, log10={math.log10(n*z/2):.2f}")
