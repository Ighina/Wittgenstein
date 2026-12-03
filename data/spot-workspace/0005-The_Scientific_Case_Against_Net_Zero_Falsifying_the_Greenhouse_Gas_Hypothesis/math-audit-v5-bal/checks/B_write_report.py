import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
paper = open(os.path.join(HERE, "..", "..", "paper.md"), encoding="utf-8").read()
F = "checks/B_C08_C09_forcing.py"
A = "checks/B_C10_C24_arith.py"


def R(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None,
                category=None, defect_location=None, exact_quote=None, evidence="",
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
                passes={}, alternate_readings=[], prover_hint="prove", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    return base


revs = [
    R(claim_id="C08", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85,
      severity="critical", category="Misapplied result",
      defect_location="Eq. (3) and its evaluation, l. 116 and l. 124",
      exact_quote="between 400ppmv and 800ppmv of CO₂ the cumulative expected temperature change is 0.64°C (Lambda = 0.4) and 0.81°C (Lambda = 0.5)",
      evidence=("The IPCC/Myhre (1998) forcing $F=5.35\\ln(C_t/C_0)$ uses the natural log (doubling gives "
                "$3.71$ W m$^{-2}$). The paper's numbers are reproduced only with $\\log_{10}$:\n```\n"
                "lam=0.4 Ct=800: ln -> 1.4833  log10 -> 0.6442\nlam=0.5 Ct=800: ln -> 1.8542  log10 -> 0.8053\n"
                "doubling forcing ln: 3.708  log10: 1.611\n```\nWith the formula the paper attributes to the IPCC, "
                "$\\Delta T=\\lambda\\cdot5.35\\ln 2=1.48$ / $1.85$ °C, not $0.64$ / $0.81$ °C; the stated values "
                "understate by the factor $\\ln 10\\approx2.303$."),
      checks=[F],
      passes={"restate": "ΔT = λ·5.35·Log(800/400) for λ∈{0.4,0.5}; claimed 0.64 and 0.81 °C.",
              "attack": "Evaluated both log bases; only log10 reproduces the numbers.",
              "proof_steps": "Eq.(3) attributed to IPCC: OK only if Log=ln; evaluation uses log10: WRONG w.r.t. the cited formula.",
              "hypothesis_ledger": "λ range stated l.122; base of Log never stated.",
              "cross_statement": "Feeds C09 (upper limit 0.81) and l.250 (~0.5 °C per doubling)."},
      alternate_readings=[
          "Log = ln (the IPCC convention the paper cites): claim false (1.48 / 1.85 °C).",
          "Log = log10: arithmetic matches, but Eq. (3) is then not the IPCC formula it is attributed to (5.35 is calibrated for ln) and forcing is understated 2.3x. Defect exists under both readings."],
      prover_hint="refute",
      prover_note="With Real.log: 0.4*5.35*log 2 > 1.4 > 0.65, contradicting 0.64; log 2 > 0.69 suffices."),
    R(claim_id="C09", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9,
      severity="critical", category="Counterexample",
      defect_location="l. 146, conclusion drawn from Eqs. (3)-(4) and Figure 1",
      exact_quote="The upper limit is ~0.81°C.",
      evidence=("Under the paper's own model $\\Delta T=\\lambda\\cdot5.35\\log(C_t/C_0)$ the logarithm is unbounded, "
                "so there is no upper limit. At $C_t=1000$ ppmv (inside Figure 1's own axis, l. 139) with $\\lambda=0.5$:\n```\n"
                "lam=0.5 C0=400 Ct=1000: ln -> 2.4511  log10 -> 1.0645\n"
                "log10, lam=.5: dT exceeds 0.81 for Ct > 803.3\nln, lam=.5: dT exceeds 0.81 for Ct > 541.5\n```\n"
                "0.81 °C is just the 400→800 ppmv value (C08), not a supremum; diminishing returns (concavity) is not boundedness."),
      counterexample="C0=400, Ct=1000 ppmv, λ=0.5: ΔT = 1.06 °C (log10) or 2.45 °C (ln) > 0.81 °C",
      checks=[F],
      passes={"restate": "sup over Ct≥400 of λ·5.35·Log(Ct/400), λ≤0.5, is ≈0.81.",
              "attack": "Ct=1000 (within Fig. 1 range) exceeds 0.81 in either base.",
              "proof_steps": "'logarithmic absorption ⇒ upper limit': WRONG (log unbounded); value read at 800 ppmv: point value only.",
              "hypothesis_ledger": "Unchanged Sun stated; no cap on Ct stated anywhere.",
              "cross_statement": "Inherits the base-of-log defect from C08; with ln even the 800 ppmv value is 1.85 °C."},
      alternate_readings=["'Upper limit' read as the 400→800 ppmv increment only: reduces to C08, itself defective under ln."],
      prover_hint="refute",
      prover_note="Witness Ct=1000: 0.5*5.35*logb 10 2.5 > 0.82 since log10 2.5 > 0.39."),
    R(claim_id="C10", confidence=0.95,
      evidence="$32.7\\times100/760=4.3026$, rounds to 4.3.\n```\nC10 Ea% = 4.302631578947369\n```",
      checks=[A],
      passes={"restate": "32.7·100/760 ≈ 4.3", "attack": "direct computation", "proof_steps": "OK",
              "hypothesis_ledger": "Er, Ea stated l.212-214", "cross_statement": "used by C11, C12; consistent"},
      prover_hint="prove", prover_note="norm_num: |32.7*100/760 - 4.3| < 0.05."),
    R(claim_id="C11", confidence=0.75,
      evidence=("Arithmetic holds: $0.043\\times420=18.06\\approx18$; with 1 ppmv $=2.13$ PgC $=7.805$ Pg CO$_2$, "
                "$32.7/7.805=4.19$ ppmv/yr.\n```\nC11 0.043*420 = 18.06  32.7/k = 4.1898\n```\n"
                "Flux share = accumulated stock share is a modelling (steady-state, equal residence time) assumption, consistent with "
                "the paper's equivalence principle (l. 206) and its ~4.3 yr residence time ($4.19\\times4.3\\approx18$). Not a checkable "
                "mathematical defect. The conversion 1 ppmv ≈ 7.8 Pg CO₂ is never stated (note for formaliser)."),
      checks=[A],
      passes={"restate": "0.043·420≈18; 32.7 Pg/yr ≈ 4.19 ppmv/yr", "attack": "recomputed both",
              "proof_steps": "percent of stock: OK; flux→stock: GAP (modelling assumption)",
              "hypothesis_ledger": "implicit 7.8 Pg/ppmv; implicit steady state",
              "cross_statement": "Consistent with C10; contrasts with Skrable 46.84 ppmv at l.246 (see C24)."},
      prover_hint="prove", prover_note="Arithmetic only: |0.043*420-18|<0.1 and |32.7/7.8046-4.19|<0.01."),
    R(claim_id="C12", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
      category="Cross-statement inconsistency",
      defect_location="l. 222, parenthetical '~1% of total CO₂ in air'",
      exact_quote="~1% of total CO₂ in air",
      evidence=("$8/32.7=24.5\\%$ (OK) and $8/7.8=1.03$ ppmv (OK), but $8/760=1.05\\%$ is a share of the annual *flux* $E_r$, "
                "not of 'total CO₂ in air'. The same sentence contradicts it: $1.03/420=0.245\\%$ of atmospheric CO₂; the stock is "
                "$420\\times7.805\\approx3278$ Pg, of which 8 Pg is $0.244\\%$.\n```\n"
                "C12 8/32.7 = 0.2446  8/760 = 0.01053  8/k ppmv = 1.025\n"
                "C12 atmospheric stock Pg CO2 = 3277.9  8 Pg as % of stock = 0.244  1.03/420 % = 0.245\n```\n"
                "Overstates the stock share ~4x; the 'small' conclusion is not reversed, hence minor."),
      checks=[A],
      passes={"restate": "8/32.7≈25%; 8 Pg ≈1% of CO₂ in air; 8 Pg≈1.03 ppmv",
              "attack": "compared '1% of air' against 1.03/420",
              "proof_steps": "25%: OK; 1%: WRONG label (flux denominator); 1.03 ppmv: OK",
              "hypothesis_ledger": "implicit 7.8 Pg/ppmv",
              "cross_statement": "Inconsistent with the 420 ppmv stock of l.218 and with its own 1.03 ppmv."},
      alternate_readings=["'total CO₂ in air' read as total CO₂ emitted to air per year (760 Pg/yr): 1% then holds, but this strains 'in air'."],
      prover_hint="refute", prover_note="Under the stock reading: 1.03/420 < 0.003, far from 0.01."),
    R(claim_id="C13", confidence=0.85,
      evidence=("$10/7.805=1.281$ ppmv ≈ 1.28.\n```\nC13 10/k = 1.2813\n```\nArithmetic correct. Non-math note: 10 Pg fossil-fuel CO₂ "
                "sits oddly against Ea = 32.7 Pg/yr (mostly fossil) and logistics 8 Pg; a data-source issue."),
      checks=[A],
      passes={"restate": "10 Pg CO₂ ≈ 1.28 ppmv", "attack": "recomputed", "proof_steps": "OK",
              "hypothesis_ledger": "implicit 7.8 Pg/ppmv", "cross_statement": "same conversion as C11, C12"},
      prover_hint="prove", prover_note="|10/7.8046 - 1.28| < 0.005."),
    R(claim_id="C23", confidence=0.55,
      evidence=("Residence time = stock/outflux. With the paper's own figures (420 ppmv ≈ 3278 Pg CO₂, $E_r=760$ Pg/yr) "
                "$\\tau=4.31$ yr, slightly above 4.1; with IPCC AR5's 829 PgC stock $\\tau=4.0$.\n```\n"
                "C23 tau = stock/Er = 4.313 ; with 829 PgC 3.997\n```\nThe 3.0-4.1 range is cited from Harde (2017), not derived; "
                "roughly consistent with l. 218 '3 to 5 years' and l. 246 '~5 years'. Residence vs adjustment time conflation is "
                "a physics-interpretation issue, not a checkable arithmetic defect."),
      checks=[A],
      passes={"restate": "τ = M/F_out ∈ [3.0, 4.1] yr", "attack": "recomputed from paper's numbers: 4.3 yr",
              "proof_steps": "cited, no derivation: GAP", "hypothesis_ledger": "none stated",
              "cross_statement": "mild tension with 4.3 yr from l.212/218 numbers; '3 to 5' at l.218, '~5' at l.246"},
      prover_hint="unclear",
      prover_note="Depends on which IPCC stock/flux data; with the paper's numbers τ≈4.3, outside [3.0,4.1]."),
    R(claim_id="C24", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="minor",
      category="Cross-statement inconsistency",
      defect_location="l. 252 vs l. 246: Skrable et al. (2022) cited for two incompatible values",
      exact_quote="it is small ~18 ppmv (Skrable et al., 2022;",
      evidence=("l. 246: 'Skrable et al., (2022), show that accumulated human CO₂ is 11% of CO₂ in air or ~46.84 ppmv'. "
                "l. 252 cites the same Skrable et al. (2022) for a human contribution of '~18 ppmv'. $46.84/18=2.60$; both cannot be "
                "Skrable's figure. The 11% arithmetic is fine ($0.11\\times420=46.2$, $46.84/420=11.15\\%$).\n```\n"
                "C24 0.11*420 = 46.2  46.84/420 = 0.1115  46.84 vs 18 ratio 2.602\n```"),
      checks=[A],
      passes={"restate": "11% of air ≈ 46.84 ppmv; Skrable supports ~18 ppmv", "attack": "compared the two citations",
              "proof_steps": "11%≈46.84: OK; Skrable ⇒ ~18 ppmv: WRONG (contradicts l.246)",
              "hypothesis_ledger": "420 ppmv l.218",
              "cross_statement": "l.246 vs l.252 contradict; 46.84 also vs C11's 18 ppmv"},
      prover_hint="refute",
      prover_note="46.84 vs 18 differ by 2.6x; arithmetic part (|0.11*420-46.84|/46.84 < 0.015) is provable."),
]
for r in revs:
    q = r["exact_quote"]
    if q:
        assert q in paper, (r["claim_id"], q)
out = os.path.join(HERE, "..", "audit", "adversary_B.json")
json.dump({"reviews": revs}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", os.path.abspath(out))
