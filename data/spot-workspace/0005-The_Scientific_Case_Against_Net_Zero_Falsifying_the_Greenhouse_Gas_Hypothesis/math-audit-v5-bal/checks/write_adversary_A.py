import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(os.path.dirname(AUD), "paper.md"), encoding="utf-8").read()


def R(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=[], alternate_readings=[], new_claim_suggested=None)
    base.update(k)
    return base


dbl = [5.35 * math.log(2) * l for l in (0.4, 0.5)]
dbl10 = [5.35 * math.log10(2) * l for l in (0.4, 0.5)]

reviews = [
    R(claim_id="C01", confidence=0.93,
      evidence="Symbolic check: from $PV=nRT$, $n=m/M$, $\\rho=m/V$, sympy gives $T=MPV/(Rm)=PM/(\\rho R)$; difference with Eq. (2) simplifies to 0. The 'p' in `PM/pR` is the paper's ASCII for $\\rho$ (l. 100), so Eq. (2) reads $T=PM/(\\rho R)$.",
      checks=["checks/C01_C02_eq2_units.py"],
      passes=dict(restate="For positive P,V,m,M,R: PV=(m/M)RT and rho=m/V imply T=PM/(rho R).",
                  attack="Positivity of m,V,M,R needed for division; physically given. PM/pR read as PM/(pR).",
                  proof_steps="No proof given; substitution n=m/M, V=m/rho: OK.",
                  hypothesis_ledger="n=m/M and rho=m/V implicit (definitions of molar mass and density); positivity implicit.",
                  cross_statement="Units issue belongs to C02."),
      alternate_readings=["PM/pR read left-to-right as (PM/p)*R would be wrong, but that reading is uncharitable; the standard reading PM/(rho R) is correct."],
      prover_hint="prove", prover_note="field_simp after substituting n=m/M, V=m/rho with m,V,M,R,rho>0."),
    R(claim_id="C02", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="minor",
      category="Domain/Constraint violation",
      defect_location="definition list under Eq. (2), l. 98 (repeated in Table 1 sources, l. 106)",
      exact_quote="R = gas constant (m³ K⁻¹ mole⁻¹ kg) = 8.314",
      evidence="Dimensional analysis in base units [kg, m, s, K, mol]: true $R=8.314\\,\\mathrm{J\\,K^{-1}mol^{-1}}$ has dims [1, 2, -2, -1, -1]; the paper's 'm³ K⁻¹ mole⁻¹ kg' has dims [1, 3, 0, -1, -1] (script: `equal? False`). With the paper's units, Eq. (2) $T=PM/(\\rho R)$ (P in Pa, M in kg/mol, $\\rho$ in kg m⁻³) has dims [0, -1, -2, 1, 0], not kelvin; with the correct $R$ it gives [0,0,0,1,0]. The value 8.314 is right only for J K⁻¹ mol⁻¹ (= m³ Pa K⁻¹ mol⁻¹). Separately, Eq. (2) gives kelvin with P in kPa only if M is in g/mol, a unit the definition of M (l. 97, 'mean molecular weight') never states; it surfaces only in note (4), l. 106. Numerics work with R in J/(mol K) and M in g/mol: Earth 101.3*28.97/(1.225*8.314)=288.1 K; Venus 9200*43.45/(65*8.314)=739.7 K.",
      counterexample="Stated units of R have dims kg m³ K⁻¹ mol⁻¹ vs correct kg m² s⁻² K⁻¹ mol⁻¹; Eq. (2) then returns m⁻¹ s⁻² K, not K.",
      checks=["checks/C01_C02_eq2_units.py"],
      passes=dict(restate="R=8.314 in units m³ K⁻¹ mol⁻¹ kg, and Eq. (2) with P[kPa], rho[kg m⁻³], M gives T[K].",
                  attack="Dimension vectors computed; mismatch.",
                  proof_steps="No proof; the stated unit is WRONG.",
                  hypothesis_ledger="Unit of M unstated; the kPa / g/mol pairing is implicit and works numerically.",
                  cross_statement="Same wrong unit repeated at l. 106 (Table 1 sources)."),
      alternate_readings=["'m³ K⁻¹ mole⁻¹ kg' could be a garbled 'm³ Pa K⁻¹ mol⁻¹' (Pa dropped); still wrong as printed, and no reading of the printed string yields J K⁻¹ mol⁻¹."],
      prover_hint="refute", prover_note="Dimension vectors [1,3,0,-1,-1] and [1,2,-2,-1,-1] differ; decide by vector inequality."),
    R(claim_id="C03", outcome="PROOF_DEFECT", error_detected=True, confidence=0.78, severity="critical",
      category="Invalid inference",
      defect_location="Ideal Gas Law section, l. 102 (Venus sentence) and l. 104 (inference from agreement)",
      exact_quote="The Ideal Gas Law predicts a high atmospheric temperature for Venus simply because the atmospheric pressure is so great (90 times that of Earth).",
      evidence="(i) Eq. (2) $T=PM/(\\rho R)$ is the equation of state; it fixes $T$ from $P$ **and** $\\rho$ (and $M$). Pressure alone does not: $T\\propto P/\\rho$. Venus/Earth pressure ratio is ~90 but $P/\\rho$ is 141.5 vs 82.7 (ratio ~1.7) and the temperature ratio is 739.7/288.1 ~ 2.57 (script). At fixed density a 90x pressure would give 90x temperature; so 'simply because the pressure is so great' does not follow. The paper's own set-up contradicts a pressure-only explanation: l. 106 evaluates Jupiter, Saturn, Uranus and Neptune at the same 101.3 kPa as Earth, yet they have very different temperatures. (ii) Circularity: $\\rho$ in Table 1 is the measured density, itself set by the actual temperature at that pressure. Given measured $P,\\rho,M$, Eq. (2) must reproduce measured $T$ for any near-ideal gas, whatever heated it. 'Excellent agreement with measured values' is therefore automatic and carries no information about the greenhouse effect, so 'suggesting that the greenhouse effect is very small or non-existent' (l. 104) does not follow. Table 1 is absent from the manuscript text, so the agreement itself cannot be rechecked numerically.",
      counterexample="Same pressure (101.3 kPa) for Earth and the gas giants (l. 106) gives very different temperatures; Venus: P ratio 90 vs T ratio 2.57.",
      checks=["checks/C01_C02_eq2_units.py"],
      passes=dict(restate="Computing T from measured P, M, rho and matching measured T shows the greenhouse effect is negligible; Venus is hot because P is high.",
                  attack="Eq. (2) is an identity of state; rho is measured at the actual T. Pressure-only reading refuted by P/rho ratios.",
                  proof_steps="Agreement of Eq. (2) with data: OK (expected) | 'therefore GHE negligible': WRONG (an identity cannot discriminate causes) | 'Venus hot simply because P large': WRONG (T depends on P/rho).",
                  hypothesis_ledger="Stated restriction P>10 kPa is irrelevant to the gap; implicit assumption that rho is independent of T is unstated and false.",
                  cross_statement="l. 106 (gas giants at 101.3 kPa with different T) contradicts the pressure-only explanation."),
      alternate_readings=["Charitable: 'pressure' stands for the full (P, rho, M) state. Then the Venus computation is fine, but the causal conclusion about the greenhouse effect still does not follow (circularity)."],
      prover_hint="refute", prover_note="Exhibit two states with equal P and different T (vary rho); the identity holds for all, so it cannot decide causes."),
    R(claim_id="C04", confidence=0.95, evidence="288 - 255 = 33 (script).", checks=["checks/C04_C05_arith.py"],
      passes=dict(restate="288 K - 255 K = 33 K.", attack="Exact integer arithmetic.", proof_steps="OK.",
                  hypothesis_ledger="None.",
                  cross_statement="Attribution to 'adiabatic auto-compression' is a cited interpretation, not arithmetic; not assessed."),
      prover_hint="prove", prover_note="norm_num."),
    R(claim_id="C05", confidence=0.94,
      evidence="690/101300 = 0.6811 % -> 0.68 %; 900/101300 = 0.8885 % -> 0.89 % (script).",
      checks=["checks/C04_C05_arith.py"],
      passes=dict(restate="690/101300 ~ 0.68 %, 900/101300 ~ 0.89 %.", attack="Rounding to 2 d.p. checked.",
                  proof_steps="OK.", hypothesis_ledger="Earth pressure 101.3 kPa from l. 106.",
                  cross_statement="Consistent with the 'over 10 kPa' restriction excluding Mars."),
      prover_hint="prove", prover_note="norm_num with tolerance 0.005."),
    R(claim_id="C06", confidence=0.55,
      evidence=("Cited numerical result (Coe et al. 2021), not derivable from the paper. 'Sensitivity to doubling CO₂ ... including 0.06°C from CH₄ and 0.08°C from N₂O' is incoherent if read literally (a CO₂-only doubling has no CH₄/N₂O contribution), but a charitable reading exists (per-gas doubling values reported alongside, or a total over several gases), so no finding. Cross-check with the paper's own Eqs. (3)-(4) for a doubling: natural log gives "
                f"{dbl[0]:.2f}-{dbl[1]:.2f}°C; log10 gives {dbl10[0]:.2f}-{dbl10[1]:.2f}°C (the Fig. 1 values). Different sources, different numbers; not a contradiction of this claim (the log-base issue belongs to C08)."),
      passes=dict(restate="Coe et al. computed 2xCO₂ sensitivity = 0.5°C, a total that includes 0.06 (CH₄) and 0.08 (N₂O).",
                  attack="Literal reading incoherent; charitable reading available.", proof_steps="No proof; cited.",
                  hypothesis_ledger="n/a", cross_statement="Conclusions (l. 246ff) repeat ~0.5°C; consistent."),
      alternate_readings=["Literal: CO₂-only doubling including CH₄/N₂O contributions -- incoherent.",
                          "Charitable: 0.5°C per CO₂ doubling, with CH₄ and N₂O doubling values reported alongside -- consistent."],
      prover_hint="unclear", prover_note="Not formalizable beyond the cited numbers; leave to citation check."),
    R(claim_id="C07", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
      category="Misapplied result",
      defect_location="Greenhouse gas section, l. 112, last sentence",
      exact_quote="because absorption is logarithmic (Beer-Lambert Law of attenuation) – a law of diminishing returns",
      evidence="Beer-Lambert gives $I=I_0e^{-kcL}$: the absorbed fraction $1-e^{-kcL}$ is a saturating exponential in concentration (bounded by 1), and absorbance $\\log(I_0/I)\\propto kcL$ is **linear** in $c$. Neither is logarithmic in concentration. The logarithmic law used next (Eq. (3), $F=5.35\\ln(C_t/C_0)$) is a separate empirical band-wing result, not Beer-Lambert, and unlike Beer-Lambert absorption it is **unbounded** (script: at c=6400 the absorbed fraction is 1.0000 while 5.35 ln(c/400) = 14.8 and still growing). The local conclusion 'diminishing returns' survives (both are concave), so the sentence is a misattribution; it matters downstream because l. 146 (C09) conflates bounded Beer-Lambert saturation with the unbounded log law to assert an 'upper limit'.",
      checks=["checks/C07_beer_lambert.py"],
      passes=dict(restate="By Beer-Lambert, absorption is logarithmic in concentration, hence diminishing returns and no significant future warming.",
                  attack="Computed Beer-Lambert absorbed fraction, absorbance and the log law for c in 0..6400.",
                  proof_steps="'absorption is logarithmic (Beer-Lambert)': WRONG (B-L is exponential; absorbance linear) | 'diminishing returns': OK under either law | 'will not lead to significant changes': GAP (log law unbounded).",
                  hypothesis_ledger="Band saturation used implicitly, never stated.",
                  cross_statement="Feeds C09's 'upper limit ~0.81°C', which needs boundedness that Eq. (3) lacks."),
      alternate_readings=["'absorption is logarithmic' = absorbance defined as log(I0/I): true as a definition, but absorbance is linear in c, so no diminishing returns follow.",
                          "'logarithmic' used loosely for 'concave/saturating': attribution to Beer-Lambert fine, but the bounded/unbounded distinction is lost."],
      prover_hint="refute", prover_note="1-exp(-kc) is bounded while a*ln(c)+b (a>0) is unbounded; they differ as c -> infinity."),
    R(claim_id="C22", confidence=0.6,
      evidence="80/20 = 4 (IPCC warming attribution) vs '200 times' (Lightfoot & Mamer's back-radiation conclusion); concentration ratio 5%/0.04% = 125 (script). Different quantities from different sources; the paper presents 200x as L&M's conclusion after analysing (and disputing) the IPCC attribution, so there is no internal arithmetic contradiction. Minor: the paraphrase at l. 156 ('is 200 times') drops the 'up to' of the quotation at l. 158 ('up to 200 times larger'), turning an upper bound into an equality -- a misquote, not a mathematical error.",
      checks=["checks/C04_C05_arith.py"],
      passes=dict(restate="Back-radiation effect of water vapour = 200 x that of CO₂ (per L&M 2017).",
                  attack="Compared with the 80/20 ratio and the concentration ratio.", proof_steps="Cited; no derivation.",
                  hypothesis_ledger="n/a",
                  cross_statement="l. 156 'is 200 times' vs l. 158 'up to 200 times' -- paraphrase drops the bound qualifier."),
      alternate_readings=["If 200x were derived from the 80/20 attribution it would be wrong (ratio 4); the text does not claim that derivation."],
      prover_hint="unclear", prover_note="Cited physical claim; only 80/20=4 is formalizable and it is not asserted equal to 200."),
]

for r in reviews:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper, r["claim_id"]
with open(os.path.join(AUD, "audit", "adversary_A.json"), "w", encoding="utf-8") as f:
    json.dump({"reviews": reviews}, f, ensure_ascii=False, indent=1)
print("ok", len(reviews))
