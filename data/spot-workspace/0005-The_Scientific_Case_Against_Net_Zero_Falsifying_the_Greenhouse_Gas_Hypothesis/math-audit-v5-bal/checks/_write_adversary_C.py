import json, os
AUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(AUD, '..', 'paper.md'), encoding='utf-8').read()


def R(cid, outcome, err, conf, sev, cat, loc, quote, ev, checks, passes, hint, note,
      cex=None, alt=None, mh=None, se=None):
    if quote:
        assert quote in paper, (cid, quote)
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev,
                category=cat, defect_location=loc, exact_quote=quote, evidence=ev,
                missing_hypothesis=mh, stated_elsewhere=se, counterexample=cex, checks=checks,
                passes=passes, alternate_readings=alt or [], prover_hint=hint, prover_note=note,
                new_claim_suggested=None)


rv = []
rv.append(R("C14", "NO_DEFECT_FOUND", False, 0.85, None, None, None, None,
 "$3/7.8 = 0.385$ ppmv; physical conversion 1 ppmv CO$_2$ = 7.821 Pg CO$_2$ gives $0.3836$. Paper's implied ratio 7.895 Pg/ppmv, consistent with l.218/222/224 (7.77-7.81). Output: `food C14 l230 implied Pg/ppmv = 7.895  pg/7.81 = 0.3836`.",
 ["checks/C14_C18_conversions.py"],
 {"restate": "3 Pg CO2 mass ~ 0.38 ppmv atmospheric CO2 equivalent",
  "attack": "computed with physical 7.82 Pg/ppmv: 0.384, rounds to 0.38",
  "proof_steps": "single conversion OK",
  "hypothesis_ledger": "implicit 1 ppmv ~ 7.8 Pg CO2 (never stated, physically correct); ignores airborne fraction (paper notes half is absorbed, l.232) and CO2e vs CO2 - modelling, not arithmetic",
  "cross_statement": "same conversion as l.218/222/224/30"},
 "prove", "3/7.8 in [0.37,0.39]; norm_num.",
 alt=["Annual flux mapped to concentration without airborne fraction: arithmetic still holds; the paper does not claim a net figure here."]))
rv.append(R("C15", "NO_DEFECT_FOUND", False, 0.97, None, None, None, None,
 "Exact: $500\\cdot 7\\times10^9\\cdot 365 = 1.2775\\times10^{15}$ g = 1.2775 Pg. Output: `C15 annual breath CO2 (Pg): 1.2775`.",
 ["checks/C15_C17_breathing.py"],
 {"restate": "500 g/person/day x 7e9 x 365 = 1.2775 Pg/yr", "attack": "exact rational check",
  "proof_steps": "multiplication OK", "hypothesis_ledger": "500 g/day and 7e9 stated l.232",
  "cross_statement": "none"},
 "prove", "norm_num: 500*7e9*365 = 1.2775e15."))
rv.append(R("C16", "COUNTEREXAMPLE", True, 0.88, "minor", "Sign/Arithmetic error",
 "Human Breathing paragraph, l.232: resting baseline ppmv value",
 "0.1268ppmv resting",
 "The same quantity (7 billion people, resting, 1.2775 Pg/yr) is given two values in l.232: '~0.1638ppmv' and '0.1268ppmv resting'. With the conversion the paper uses everywhere else (~7.8 Pg CO$_2$/ppmv, l.218/222/224/230/30), $1.2775/7.8 = 0.16378$ ppmv, matching 0.1638; 0.1268 ppmv would correspond to only $0.1268\\times7.8=0.989$ Pg, not 1.2775 Pg. The 0.168% of 760 Pg is correct ($0.16809\\%$). Output:\n```\nC16 fraction of 760: 0.16809 %\n ppmv at 7.8 Pg/ppmv: 0.163782\n Pg implied by 0.1268 ppmv at 7.8: 0.98904\n```\nLikely a digit transposition (1638 -> 1268), but as written the derived resting figure is wrong and contradicts the first sentence of the paragraph.",
 ["checks/C15_C17_breathing.py"],
 {"restate": "1.2775/760 = 0.168%; 1.2775 Pg ~ 0.1638 ppmv; 'or 0.1268 ppmv resting' for the same baseline",
  "attack": "recompute with 7.8 and physical 7.82 Pg/ppmv: 0.1638/0.1636",
  "proof_steps": "0.168% OK; 0.1638 OK; 0.1268 WRONG",
  "hypothesis_ledger": "implicit 7.8 Pg/ppmv (paper's own); no reading of '7 billion resting' yields 0.1268",
  "cross_statement": "contradicts 0.1638 earlier in the same paragraph; C17's 0.24 scales from 0.1638, not 0.1268"},
 "refute", "1.2775/7.8 = 0.16378 != 0.1268 (off by >20%).",
 cex="1.2775 Pg / 7.8 Pg per ppmv = 0.1638 ppmv, not 0.1268 ppmv",
 alt=["Net of the 'half lost' absorption would give ~0.082, not 0.1268; no reading recovers 0.1268."]))
rv.append(R("C17", "PROOF_DEFECT", True, 0.7, "minor", "Cross-statement inconsistency",
 "Human Breathing paragraph, l.232: 2086 active estimate",
 "perhaps ~0.5ppmv of CO₂ in air with most people active",
 "Linear scaling by $10.4/7 = 1.486$: resting $0.1638\\to0.2434$ (matches '~0.24', so the paper scales from 0.1638, not its 0.1268). The current active value 'up to ~0.25ppmv' scales to $0.25\\times1.486=0.371$ ppmv, not ~0.5. 0.5 requires an activity factor $0.5/0.2434=2.05$, while today's stated factor is $0.25/0.1638=1.53$. Only the mixed pair (0.1268 resting with 0.25 active, factor 1.97) gives ~0.5, i.e. the 0.5 inherits the erroneous 0.1268 of C16. Output:\n```\nC17 base 0.1638 -> 2086 resting 0.2434 ; active factor 0.25/base = 1.526 ; 2086 active (0.25 scaled) = 0.3714\nfactor implied by 0.5/0.2434 = 2.055\n```\nHedged ('perhaps'), so minor; the 0.24 resting figure is correct.",
 ["checks/C15_C17_breathing.py"],
 {"restate": "2086: resting ~0.24, active ~0.5; today active up to ~0.25",
  "attack": "scale each by 10.4/7",
  "proof_steps": "0.24 OK (from 0.1638); 0.5 WRONG vs 'up to 0.25' scaled = 0.37",
  "hypothesis_ledger": "linear in population, same per-capita rates",
  "cross_statement": "0.24 uses 0.1638, 0.5 implicitly uses the 0.1268 baseline (C16)"},
 "refute", "0.25*10.4/7 = 0.371 < 0.45; the 0.24 part is provable.",
 cex="0.25 ppmv x 10.4/7 = 0.371 ppmv, not ~0.5",
 alt=["If 'up to ~0.25' is not a cap, 0.5 is an unsupported guess rather than a contradiction; still not derivable from the stated figures."]))
rv.append(R("C18", "NO_DEFECT_FOUND", False, 0.88, None, None, None, None,
 "$0.327/32.7 = 1.00\\%$; $0.327/760 = 0.0430\\%$; $0.327/7.8 = 0.0419$ ppmv (physical 7.82: 0.0418) -> ~0.042. All three consistent.",
 ["checks/C14_C18_conversions.py"],
 {"restate": "UK 0.327 Pg = 1% of 32.7, 0.043% of 760, ~0.042 ppmv",
  "attack": "recomputed all three", "proof_steps": "all OK",
  "hypothesis_ledger": "uses 32.7 and 760 from l.212-214 and implicit 7.8 Pg/ppmv",
  "cross_statement": "consistent with C10 and l.218 conversion"},
 "prove", "three divisions, norm_num with tolerance."))
rv.append(R("C19", "NO_DEFECT_FOUND", False, 0.6, None, None, None, None,
 "As printed $1.4-1.1=0.3$ tn = £300bn vs £321bn stated. The inputs are visibly rounded ('up to £1.4 trillion', '£1.1 trillion'); e.g. £1.43tn - £1.11tn = £321bn, so £321bn lies inside the rounding interval [0.2, 0.4] tn. USD: $385.2/321 = 1.2000$, an exact 1.20 USD/GBP rate, consistent. Not flagged; at most a presentation issue.",
 ["checks/C19_C20_costs.py"],
 {"restate": "£1.4tn - £1.1tn = £321bn; £321bn = $385.2bn",
  "attack": "exact subtraction gives 300; rounding interval [1.35,1.45]-[1.05,1.15] = [0.2,0.4] contains 0.321",
  "proof_steps": "subtraction GAP (rounded inputs), FX OK at 1.2",
  "hypothesis_ledger": "inputs one-decimal rounded", "cross_statement": "none"},
 "unclear", "Exact reading 1.4-1.1=0.3!=0.321 refutes; rounded reading proves. Formalise with intervals.",
 alt=["exact reading: 1.4-1.1 = 0.3 != 0.321 (arithmetic error)",
      "rounded reading: inputs to 0.1tn, difference in [0.2,0.4], 0.321 consistent"]))
rv.append(R("C20", "PROOF_DEFECT", True, 0.7, "minor", "Invalid inference",
 "Abstract item 4, l.11: per-household total",
 "All this expenditure, ~£300,000 per household in total",
 "The items enumerated as 'all this expenditure' are £78,000 + £58,000 = £136,000 per household plus £40bn/yr investment to 2050. For any plausible UK household count (26-30 m) and horizon (26-29 yr) the investment adds £35-45k per household; even additionally double-counting the gross £1.4tn (£47-54k/household) the maximum is ~£235k, well short of ~£300k. Output:\n```\nC20 hh=28.0m yrs=26: 78k+58k=136000, invest/hh=37,143, +gross 1.4tn/hh=50,000, max total=223,143\nC20 hh=26.0m yrs=29: ... max total=234,462\n```\nThe paper gives no derivation and no combination of its stated figures reaches ~£300k.",
 ["checks/C19_C20_costs.py"],
 {"restate": "78k + 58k + (40bn/yr to 2050 per household) ~ 300k",
  "attack": "swept households 26-30m, horizon 26-29 yr, even added 1.4tn gross",
  "proof_steps": "sum not shown; recomputed <= 235k -> WRONG/unsupported",
  "hypothesis_ledger": "implicit household count and horizon not stated",
  "cross_statement": "inconsistent with l.11's own components"},
 "refute", "136k + 40e9*29/26e6 + 1.4e12/26e6 < 240k < 0.9*300k.",
 cex="With 28 m households, 26 yr: 136,000 + 37,143 = £173,143 (plus 50,000 if the 1.4tn is added = £223,143)",
 alt=["If ~£300,000 is an external total (Sasse 2021) not built from the listed items, it is an unsupported citation rather than an arithmetic error; but 'All this expenditure' refers to the listed items."]))
rv.append(R("C21", "COUNTEREXAMPLE", True, 0.72, "minor", "Counterexample",
 "Kinetic theory paragraph, l.178",
 "there are 10³⁴ collisions between air molecules per second per cubic meter of gas at a pressure of 1 atmosphere",
 "Kinetic theory, hard-sphere air ($M=28.97$, $d=3.64$-$3.70$ A), 1 atm: $n=P/kT\\approx2.5\\times10^{25}$ m$^{-3}$, $z=\\sqrt2 n\\sigma\\bar v\\approx7\\times10^9$ s$^{-1}$, binary collision density $Z=nz/2\\approx 8.3$-$9.8\\times10^{34}$ m$^{-3}$s$^{-1}$ ($\\log_{10}=34.92$-$34.99$) for 273-298 K. The order of magnitude is $10^{35}$ (or $1.8\\times10^{35}$ counting per-molecule collisions without halving); $10^{34}$ is ~9x too low. Output:\n```\nT=288.15 d=3.70e-10: n=2.547e+25 m^-3, z=7.109e+09 /s, Z=n z/2=9.053e+34 m^-3 s^-1, log10=34.96\n```\nThe argument's qualitative point (very many collisions) is unaffected, hence minor.",
 ["checks/C21_collision_rate.py"],
 {"restate": "binary collision rate density of air at 1 atm ~ 1e34 m^-3 s^-1",
  "attack": "standard kinetic-theory computation over T in 273-298 K and d range",
  "proof_steps": "cited value, no derivation; recomputation gives ~9e34",
  "hypothesis_ledger": "near-surface T, hard spheres", "cross_statement": "none"},
 "refute", "Z = n^2 sigma vbar/sqrt2 with n=P/kT gives log10 Z ~ 34.95 at 288 K.",
 cex="Z(288 K, d=3.7 A) = 9.05e34 m^-3 s^-1",
 alt=["As a lower bound ('at least 10^34') it is true; as an order-of-magnitude statement it is off by ~1 decade."]))
json.dump({"reviews": rv}, open(os.path.join(AUD, 'audit', 'adversary_C.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", len(rv))
