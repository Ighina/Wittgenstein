"""Assemble audit/verdicts.json from the adversary reviews, statement audits and Lean results."""
import glob
import json
import os

A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
adv = {}
for f in glob.glob(os.path.join(A, "audit", "adversary_*.json")):
    for r in json.load(open(f, encoding="utf8"))["reviews"]:
        adv[r["claim_id"]] = r
sa = {}
for f in glob.glob(os.path.join(A, "audit", "statement_audit_*.json")):
    d = json.load(open(f, encoding="utf8"))
    rows = d if isinstance(d, list) else next((v for v in d.values() if isinstance(v, list)), [])
    for r in rows:
        sa[r["claim_id"]] = r
claims = json.load(open(os.path.join(A, "audit", "claims.json"), encoding="utf8"))["claims"]
paper = open(os.path.join(os.path.dirname(A), "paper.md"), encoding="utf8").read()

# claim: (status, error, confidence, severity, category, basis, channels, reasoning)
V = {
 "C01": ("REVIEWED_OK", False, 0.75, None, None, None, ["adversary"],
         "Simply-laced implies C symmetric; C = B under the HL16 normalisation D = I. The ε^{r/d} on l. 99 uses an undefined d (notation)."),
 "C02": ("REVIEWED_OK", False, 0.55, None, None, None, ["adversary"],
         "The 3-cycle (i,m)→(j,m−1)→(i,m−2)→(i,m) exists in Γ⁻. The OCR-garbled tikz arrow contradicts the arrow rule but is treated as an extraction artefact."),
 "C03": ("REVIEWED_OK", False, 0.55, None, None, None, ["adversary"],
         "Citation to FM23. Gap: Φ must be restricted to modules supported on V⁻ to land in A-mod."),
 "C04": ("REFUTED", True, 0.85, "critical", "Counterexample", "python", ["adversary", "python"],
         "Verified Python counterexample (checks/C04_ext_simples_asym.py, checks/C12_ext_asymmetry_A1.py, re-run by the orchestrator): graded simples at adjacent vertices of Γ⁻ (which has no 2-cycles) are locally free over Π(1), yet dim Ext¹_A is 1 in one direction and 0 in the other. GLS17's symmetry is for ungraded Ext over Π(l); graded Ext is dual only up to a degree shift. No Lean certification: module categories of A are not formalisable here (formalizable NO)."),
 "C05": ("ASSUMPTION_GAP", True, 0.7, "minor", "Missing hypothesis", "python", ["adversary", "python"],
         "Admissibility (1)–(3) is invariant under p ↦ p+1, which moves the image to the other parity class, so s ↦ (i_s,p_s) cannot be a bijection onto Î unless c ⊂ Î (compatibility with ξ) is required. Checked in checks/C05_C06_C08_admissible.py."),
 "C06": ("REVIEWED_ERROR", True, 0.65, "minor", "Cross-statement inconsistency", "informal", ["adversary", "python"],
         "With p_{s+} = p_s + 2 every arrow of Q_GLS(c) (2.7) maps to the reverse of an arrow of Γ (all arrows checked in A2, A3), so the stated bijection gives Q_GLS(c) ≅ Γ^op, not Γ. Probably an orientation-convention slip."),
 "C07": ("REVIEWED_ERROR", True, 0.7, "minor", "Cross-statement inconsistency", "informal", ["adversary"],
         "Inherits C08: the index (p_a−p_b)/2 is negative, but K_k is defined only for k > 0 (Lean-refuted). It also conflicts with the direction I_{i,m} → I_{i,m−2k} of l. 471, and the exponent is misprinted ε^{p_a−p_b/2}_i (i for i_a)."),
 "C08": ("REFUTED", True, 0.92, "minor", "Sign/Arithmetic error", "lean", ["lean", "adversary", "python"],
         "Lean proof of ¬claim compiles (witness: constant colour, p s = 2s, a = 0, b = 1, giving (p_a−p_b)/2 = −1), and the statement was audited FAITHFUL_WITH_DEVIATIONS; the witness is admissible in type A₁. In general p_{s+} = p_s + 2 forces p_b = p_a + 2m, so the index (p_a−p_b)/2 = −m is never in ℤ_{>0}, where K_k is defined (l. 473). Sign/convention error in the identification of M[a,b] (l. 190–196)."),
 "C09": ("REVIEWED_OK", False, 0.5, None, None, None, ["adversary"],
         "Read literally, M[a,0] is not an i-box when i_a ≠ i_0. Read as M[a,0} (notation of l. 182), the boxes pairwise commute and rigidity follows from Lemma 4.4, which itself rests on defective steps C30 and C31. The infinite direct sum is not addressed."),
 "C10": ("REVIEWED_ERROR", True, 0.7, "critical", "Cross-statement inconsistency", "informal", ["adversary"],
         "The vertex sets do not match: Q_GLS is a quiver on ℤ (l. 169), while M^{-∞} has summands indexed by ℤ_{<0} (and Q⁻_GLS lives on ℤ_{≤0}). The proof (l. 596) is a one-line appeal to BIRS09 Thm II.4.1, which concerns 2-CY categories / preprojective algebras, with no argument transferring it to A-mod."),
 "C11": ("REVIEWED_OK", False, 0.85, None, None, None, ["adversary", "python"],
         "Standard DWZ10 torus argument; brute-force check on A2 (checks/C11_F_multiplicative.py)."),
 "C12": ("REFUTED", True, 0.9, "critical", "Counterexample", "python", ["adversary", "python"],
         "Verified Python counterexample (checks/C12_ext_asymmetry_A1.py, re-run by the orchestrator): for sl₂, A is the path algebra of …→(1,−2)→(1,0); dim Ext¹(S₋₂,S₀) = 1 and dim Ext¹(S₀,S₋₂) = 0. Both simples are free over Π(1) = k, so even Prop 2.1's local-freeness hypothesis (dropped here) does not save (3.2). Length-2 locally free intervals over Π(2) are asymmetric too. No Lean certification: formalizable NO."),
 "C13": ("REVIEWED_OK", False, 0.85, None, None, None, ["adversary", "python"],
         "The fibre of p is in bijection with Hom_I(T', W/W') via V_z; F₂ brute force found 0 mismatches. Typos only."),
 "C14": ("PROVED", False, 0.95, None, None, None, ["lean", "adversary"],
         "Lean proof compiles (standard axioms), and the statement was audited FAITHFUL_WITH_DEVIATIONS (stability of T', W' made explicit; z taken as a lift to W)."),
 "C15": ("PROVED", False, 0.94, None, None, None, ["lean", "adversary", "python"],
         "Lean proof compiles, and the statement was audited FAITHFUL_WITH_DEVIATIONS. The specific linear data are abstracted to arbitrary ones; this generalises the claim, so the proof settles the paper's claim."),
 "C16": ("REVIEWED_ERROR", True, 0.75, "minor", "Invalid inference", "python", ["adversary", "python"],
         "The fibre is Hom_A(T', W/W') (domain T' ⊂ M1, codomain a quotient of M2), not Hom_A(M2, M_{1|W/W'}). With T' = W' = 0 the fibre is a point, while Hom_A(M2, ·) contains id. Over F₂ the literal formula gives 145 mismatches and the corrected one gives 0 (checks/C13_C16_fibres_F2.py). The affine-space conclusion (C15, Lean-proved) survives."),
 "C17": ("REFUTED", True, 0.9, "critical", "Counterexample", "python", ["adversary", "python"],
         "Verified Python counterexample (checks/C17_simples_counterexample.py, re-run by the orchestrator): type A2, M1 = S_x, M2 = S_y for the arrow x = (1,−1) → y = (2,−2) of Γ⁻. dim Ext¹(M1,M2) = 1 and Ext¹(M2,M1) = 0. The left side is (1+v_x)(1+v_y) and the right side is F_Y = 1 + v_y + v_x v_y, a difference of v_x. The same failure occurs for sl₂ (C12). The theorem as stated ('two modules over A') is false. The proof breaks at (3.13)/(3.14), which need an Ext pairing that A lacks. No Lean certification: Euler characteristics of quiver Grassmannians are not formalisable here (formalizable NO)."),
 "C18": ("REVIEWED_OK", False, 0.72, None, None, None, ["adversary"],
         "Standard constructible-function fibration formula, with gaps that can be filled (ℂ*-action, η = 0, undefined m(Y))."),
 "C19": ("REVIEWED_OK", False, 0.78, None, None, None, ["adversary"],
         "Φ descends to ℂ*-orbits with affine fibres q_η^{-1}(T',W') (C15), so χ(EF) = χ(L1)."),
 "C20": ("REVIEWED_ERROR", True, 0.78, "critical", "Misapplied result", "python", ["adversary", "python"],
         "GLS07 Prop 2.5.2 rests on the 2-CY Ext pairing of preprojective algebras. A has no non-degenerate pairing Ext¹(M1,M2) × Ext¹(M2,M1) → ℂ (C04 and C12 refuted). The ⊥-identity (3.13) fails at (T',W') = (S_x, 0) in the C17 example."),
 "C21": ("REFUTED", True, 0.86, "critical", "Invalid inference", "python", ["adversary", "python"],
         "In the C17 example L2 = {(η, S_x, 0)} has χ = 1 but C is empty (PE(M2,M1) = ∅), so C → L2 is not surjective and (3.14) fails. Rests on C20."),
 "C22": ("REVIEWED_OK", False, 0.7, None, None, None, ["adversary"],
         "The fibre P(E ∖ ⊥η') is a projective space minus a hyperplane, χ = 1. This is valid given (3.13), which itself fails (C20). ⊥d' is a typo for ⊥η'."),
 "C23": ("REFUTED", True, 0.8, "critical", "Counterexample", "python", ["adversary", "python"],
         "The summation is formally valid, but (3.16) is false at β = e_x in the C17 example (1 vs 0). The error enters at (3.14) (C21)."),
 "C24": ("REFUTED", True, 0.86, "critical", "Counterexample", "python", ["adversary", "python"],
         "In the C17 example dim Ext¹(M1,M2) = 1, yet no non-split Y1 exists (Ext¹(M2,M1) = 0) and F_{M1}F_{M2} = F_{Y2} + v_x. Also, 'Ext = 1' should read dim Ext = 1."),
 "C25": ("PROVED", False, 0.95, None, None, None, ["lean", "adversary", "python"],
         "Lean proof compiles, and the statement was audited FAITHFUL_WITH_DEVIATIONS (b_i = 2d_i supplied, since b_i is undefined in the paper)."),
 "C26": ("REVIEWED_OK", False, 0.8, None, None, None, ["adversary"],
         "The citation of HL16 Thm 4.8 is accurate up to the typo K_{i,r}^{(i)} for K_{k,r}^{(i)}."),
 "C27": ("REVIEWED_OK", False, 0.4, None, None, None, ["adversary"],
         "No counterexample to the statement. However, its proof is broken at C36 and C37 (both REVIEWED_ERROR) and invokes Theorem 3.2 (C17, refuted), so the paper leaves the statement unproved."),
 "C28": ("REVIEWED_OK", False, 0.5, None, None, None, ["adversary"],
         "No counterexample. Gaps: 'rigid M1⊕M2 ⇒ cluster monomial' is only asserted, and Ext¹(M2,M1) = 0 needs the duality (3.2), which is refuted (C12)."),
 "C29": ("REVIEWED_OK", False, 0.45, None, None, None, ["adversary"],
         "A plausible analogue of KKOP24 Thm 4.21. It is not refuted, but its proof steps C30 (Lean-refuted) and C31 are defective, and it uses Prop 4.3 in only one Ext order."),
 "C30": ("REFUTED", True, 0.95, "minor", "Algebraic manipulation", "lean", ["lean", "adversary", "python"],
         "Lean proof of ¬claim compiles at p_a = −2, p_b = 0 (left side Y_{i,0}; right side z_{i,−2}/z_{i,0} = Y_{i,−2}), and the statement was audited FAITHFUL. The ratio is the product over p_a ≤ r < p_b; the paper's range p_a < r ≤ p_b is off by one at both ends (30 of 36 Python cases fail)."),
 "C31": ("REVIEWED_ERROR", True, 0.72, "minor", "Cross-statement inconsistency", "informal", ["adversary"],
         "With g = e_a − e_b and the paper's own convention 0 → M → I^{g⁻} → I^{g⁺} (l. 601), M = ker(I_b → I_a), the reverse of what is stated, so '= M[a,b] by our definition' does not follow. It also inherits the negative index of C08."),
 "C32": ("REVIEWED_OK", False, 0.45, None, None, None, ["adversary"],
         "The statement is plausible, but its proof depends on the unjustified exact sequence C35 (REVIEWED_ERROR), so the paper leaves it unproved."),
 "C33": ("REVIEWED_OK", False, 0.65, None, None, None, ["adversary"],
         "The citation is correct; notational slips only (Y⁻ for W⁻, polynomial ring instead of Laurent ring)."),
 "C34": ("REVIEWED_OK", False, 0.75, None, None, None, ["adversary"],
         "Comparing highest ℓ-weight monomials gives g' = g1 + g2."),
 "C35": ("REVIEWED_ERROR", True, 0.7, "critical", "Invalid inference", "informal", ["adversary"],
         "The exact sequence 0 → M1 → T → M2 → 0 ('It is easy to see') does not follow from g' = g1 + g2 and injective presentations; terms can cancel (e.g. boxes [a,b], [b,c] give g' = e_a − e_c). Theorem 4.5's proof rests on it."),
 "C36": ("REVIEWED_ERROR", True, 0.7, "critical", "Invalid inference", "informal", ["adversary"],
         "Equal F-polynomials and g-vectors yield no maps between modules. The data are also fitted by T = M1⊕M2, where the sequence splits and T does not appear on the right side of Theorem 3.2."),
 "C37": ("REVIEWED_ERROR", True, 0.8, "critical", "Invalid inference", "informal", ["adversary"],
         "'T appears on the right ⇒ Y = T for all Y' is a non sequitur. The contradiction F_T = 2F_T rests on it, so Prop 4.3 (⇒) is unproved; Theorem 3.2, which it invokes, is also refuted (C17)."),
 "C38": ("REVIEWED_OK", False, 0.8, None, None, None, ["adversary"],
         "Affine fibres give χ(Gr_β(m(η))) = χ(Im q_η). Cosmetic: q lacks a subscript, and L1 is reused."),
}
REFUTED = {k for k, v in V.items() if v[0] == "REFUTED"}

out = []
for c in claims:
    cid = c["claim_id"]
    st, err, conf, sev, cat, basis, chans, reasoning = V[cid]
    a = adv.get(cid, {})
    rd = [d for d in c.get("depends_on", []) if d in REFUTED]
    if rd:
        reasoning += " Rests on " + ", ".join(rd) + " (refuted)."
    q = a.get("exact_quote") if err else None
    if q and q not in paper:
        q = c.get("key_quote")
    if err and not q:
        q = c.get("key_quote")
    devs = []
    if cid in sa:
        for k in ("deviations", "declared_deviations"):
            if isinstance(sa[cid].get(k), list):
                devs = sa[cid][k]
                break
    out.append({
        "claim_id": cid, "audit_status": st, "error_detected": err, "confidence": conf,
        "severity": sev, "category": cat, "exact_quote": q,
        "evidence": a.get("evidence", ""), "reasoning": reasoning, "channels": chans,
        "refutation_basis": basis if err else None,
        "missing_hypothesis": a.get("missing_hypothesis") if (st == "ASSUMPTION_GAP" or cid in ("C17", "C20", "C21", "C23", "C24")) else None,
        "deviations": devs, "checks": a.get("checks", []), "informal_review": a,
    })

summary = (
    "38 claims inventoried; 5 formalised in Lean, each statement independently audited (all faithful). "
    "Lean PROVED C14, C15 (Lemma 3.1) and C25 (Theorem 4.1 monomial reindexing); Lean REFUTED C08 "
    "(the index (p_a−p_b)/2 of K in the identification of M[a,b] is always negative) and C30 (the dominant-monomial "
    "identity in Lemma 4.4's proof is off by one at both endpoints). The central finding comes from verified Python "
    "counterexamples, not Lean (no faithful Lean statement exists for Euler characteristics of quiver Grassmannians): "
    "the Ext-duality (2.5)/(3.2) fails for A because Γ⁻ has no 2-cycles (simples at adjacent vertices have Ext¹ of "
    "dimension 1 one way and 0 the other, even when locally free), so GLS07 Prop 2.5.2 is misapplied, (3.14) fails and "
    "the main multiplication formula Theorem 3.2 is false as stated (A2 example: both sides differ by v_x), as is its "
    "corollary (3.17). Section 4 proofs (Prop 4.3, Theorem 4.5) contain unjustified steps (C35–C37) and invoke the "
    "refuted Theorem 3.2; Theorem 2.3's Gabriel-quiver claim has mismatched vertex sets and only a one-line citation. "
    "Lean and the adversary agreed on every claim both examined."
)
json.dump({"verdicts": out, "verdict": "CRITICAL_ERRORS", "verdict_confidence": 0.85, "summary": summary},
          open(os.path.join(A, "audit", "verdicts.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(out), "verdicts written")
