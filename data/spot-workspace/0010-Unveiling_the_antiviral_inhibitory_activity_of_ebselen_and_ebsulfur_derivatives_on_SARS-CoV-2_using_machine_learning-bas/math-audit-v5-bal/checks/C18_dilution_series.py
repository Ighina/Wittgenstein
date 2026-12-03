# C18: methods (l.100) say compounds were prepared at 500 uM and "twofold serially
# diluted to 8 concentrations".  Results (l.156) say cytotoxicity "was not observed ...
# in any tested concentrations to 100 uM" and conclude CC50 > 100 uM.
# Which concentrations does the stated protocol actually produce?
series = [500.0 / 2**k for k in range(8)]
print("8-point twofold series from 500 uM:")
print("  " + ", ".join(f"{c:g}" for c in series))
print("  min =", min(series), "uM   max =", max(series), "uM")
print("  is 100 uM one of the tested points?", any(abs(c - 100) < 1e-9 for c in series))
print("  points above 100 uM (silently dropped by the 'to 100 uM' wording):",
      [c for c in series if c > 100])
print("  highest tested point at or below 100 uM:", max(c for c in series if c <= 100), "uM")
print()
print("Strongest conclusion the data support if no toxicity at ANY of the 8 points: CC50 > 500 uM")
print("Strongest conclusion if only points <= 100 uM are considered: CC50 > 62.5 uM")
print("Paper's conclusion: CC50 > 100 uM  -> matches neither reading exactly")
print()
# P12 cross-check
cc50_p12 = 51.58
print(f"P12 CC50 = {cc50_p12} +/- 5.90 uM; tested antiviral concentrations above it:",
      [c for c in series if c > cc50_p12])
print("  -> P12's antiviral readout at those points is confounded by cytotoxicity")
