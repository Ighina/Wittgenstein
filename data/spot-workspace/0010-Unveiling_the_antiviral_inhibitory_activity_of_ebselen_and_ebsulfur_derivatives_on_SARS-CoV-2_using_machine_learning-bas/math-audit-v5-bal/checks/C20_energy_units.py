# C20: is "-16.15 kcal/mol binding interaction energy" compatible with the paper's own
# enzyme assay (P8 leaves 64.5% residual MPro activity at 100 uM, l.154)?
# and with the k_B T units in which the 2D-FEL is reported (l.110, l.158)?
from math import log, exp

R_kcal = 1.987204e-3      # kcal/(mol K)
T = 300.0
RT = R_kcal * T           # kcal/mol  == 1 k_B T per molecule
print(f"RT at T={T} K : {RT:.4f} kcal/mol  (= 1 k_B T)")

dG = -16.15               # kcal/mol, as quoted at l.158 and l.166
print(f"-16.15 kcal/mol = {dG/RT:.2f} k_B T  (so the FEL depth, if this were it, is ~27 k_B T)")

Kd = exp(dG / RT)         # mol/L, standard state 1 M
print(f"If -16.15 kcal/mol is a binding free energy: Kd = exp(dG/RT) = {Kd:.3e} M = {Kd*1e12:.2f} pM")

# What the enzyme assay allows. 64.5% residual activity at [I] = 100 uM.
# Simple competitive/one-site occupancy: residual = 1/(1 + [I]/IC50)  ->  IC50 = [I]*res/(1-res)
I = 100e-6
res = 0.645
IC50 = I * res / (1 - res)
print(f"Residual activity {res:.3f} at [I]={I*1e6:.0f} uM  ->  apparent IC50 = {IC50*1e6:.1f} uM")
dG_exp = RT * log(IC50)
print(f"Free energy corresponding to that IC50 (as a Ki proxy): {dG_exp:.2f} kcal/mol")
print(f"Discrepancy with the quoted -16.15 kcal/mol: {abs(dG - dG_exp):.2f} kcal/mol, "
      f"i.e. a factor {IC50/Kd:.2e} in affinity ({log(IC50/Kd,)/log(10):.1f} orders of magnitude)")

# Range of potencies the training data would have to contain for -16.15 to be sane
for pic in (4.0, 5.0, 6.0, 7.0):
    ic = 10 ** (-pic)
    print(f"  pIC50(-log10) = {pic}: IC50 = {ic*1e6:9.4f} uM -> dG = {RT*log(ic):7.2f} kcal/mol")
