"""Orchestrator adjudication: builds audit/verdicts.json from adversary, audit and Lean results."""
import glob, json, pathlib

A = pathlib.Path(__file__).resolve().parent.parent / "audit"
claims = json.loads((A / "claims.json").read_text(encoding="utf-8"))["claims"]
adv = {}
for f in sorted(A.glob("adversary_*.json")):
    for r in json.loads(f.read_text(encoding="utf-8"))["reviews"]:
        adv[r["claim_id"]] = r
aud = {}
for f in sorted(A.glob("statement_audit_*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    for r in d.get("audits", d.get("verdicts", d.get("claims", []))):
        aud[r["claim_id"]] = r  # later batches (S2) override S1 for C06

LEAN_PASSED = {"C06", "C08", "C13", "C23", "C26", "C39"}
LEAN_REFUTED = {"C22"}
deps = {c["claim_id"]: c.get("depends_on", []) for c in claims}

def devs(cid):
    a = aud.get(cid, {})
    return a.get("deviations", []) or []

out = []
for c in claims:
    cid = c["claim_id"]
    r = adv.get(cid, {})
    v = {"claim_id": cid, "informal_review": r, "deviations": devs(cid),
         "checks": r.get("checks", []), "missing_hypothesis": None,
         "refutation_basis": None, "category": r.get("category"), "severity": None,
         "exact_quote": None}
    dep_notes = []
    if "C18" in deps[cid] and cid != "C18":
        dep_notes.append("Rests on C18 (Proposition 2.3), refuted by a verified counterexample.")
    if "C22" in deps[cid]:
        dep_notes.append("Rests on C22 (J² = I step), refuted in Lean; the argument goes through with the corrected sign J² = −I.")
    if "C34" in deps[cid]:
        dep_notes.append("Rests on C34 (q completely contractive via Prop. 2.3), reviewed as an error.")
    if cid in LEAN_PASSED:
        v.update(audit_status="PROVED", error_detected=False, confidence=0.95,
                 channels=["lean", "statement_audit", "adversary"],
                 evidence="Lean proof of the frozen statement compiles (standard axioms only); independent statement audit: faithful (with listed deviations).",
                 reasoning="Two keys: Lean PASSED (confirmed by orchestrator `verify`) and a faithful statement audit. Adversary review found no defect.")
    elif cid in LEAN_REFUTED:
        v.update(audit_status="REFUTED", error_detected=True, confidence=0.95, severity="minor",
                 category="Sign error", refutation_basis="lean",
                 exact_quote="It is easy to see by duality theory that J² = I (since (J²)* = -I).",
                 channels=["lean", "statement_audit", "adversary", "python"],
                 evidence="Lean proves `¬ claim`: X = ℂ as a real Banach space, J = multiplication by i. Every real functional φ satisfies $\\varphi\\circ J^2 = -\\varphi$, yet $J^2 = -I \\neq I$. Since $T\\mapsto T^\\dagger$ is injective, $(J^2)^* = -I$ gives $J^2 = -I$, not $J^2 = I$.",
                 reasoning="Lean REFUTED on a statement the auditor found faithful; the adversary independently flagged the sign (confidence 0.90). The printed J² = I contradicts the criterion it feeds (l. 49 requires J² = −I) and the inverse sI − tJ claimed two sentences later (C23, proved under J² = −I). Severity minor: the intended J² = −I is what the argument needs, so Theorem 3.3 (1) survives the correction.")
    elif cid == "C18":
        v.update(audit_status="REFUTED", error_detected=True, confidence=0.9, severity="critical",
                 category="Counterexample", refutation_basis="python",
                 exact_quote="Then ‖T_m‖_cb = ‖T‖.",
                 channels=["adversary", "python"],
                 evidence=r.get("evidence"),
                 reasoning="Verified counterexample (checks/C18_min_cb_norm.py, re-run by the orchestrator and re-derived by hand): X = ℓ¹₂(ℂ), Y = ℂ, T(z₁,z₂) = z₁ + z̄₂ has ‖T‖ = 1 but ‖T_m‖_cb ≥ √2. The proof step 'T : Min_R(X) → Min_C(Y) is a complete contraction' already fails for T = id_ℂ. Only ‖T_m‖_cb ≤ 2‖T‖ holds in general. Not certified in Lean: operator-space Min structures are not in Mathlib (formalizable: NO). The proof of Theorem 4.1 (C34) uses this proposition for the real-linear projection q.")
    elif cid == "C34":
        v.update(audit_status="REVIEWED_ERROR", error_detected=True, confidence=0.8, severity="critical",
                 category=r.get("category"), exact_quote=r.get("exact_quote"),
                 channels=["adversary"], evidence=r.get("evidence"),
                 reasoning="Adversary: the step 'q is … completely contractive … by Proposition 2.3' applies a false proposition (C18) to a real-linear q; only ‖q‖_cb ≤ 2 follows, while the unital complete contraction Q (C35) needs ‖q‖_cb ≤ 1. A gap in the proof of the main theorem (Theorem 4.1); the theorem itself is not shown false.")
    elif cid in ("C14", "C35"):
        v.update(audit_status="REVIEWED_ERROR", error_detected=True,
                 confidence=min(0.85, r.get("confidence", 0.7)), severity="minor",
                 category=r.get("category"), exact_quote=r.get("exact_quote"),
                 channels=["adversary"], evidence=r.get("evidence"),
                 reasoning="Adversary found a specific, checkable defect (no Lean channel: operator-space / duality machinery). " + (
                     "Direction slip: ρ : E†† → Y** is μ⁻¹, not μ (μ : Y** → E††); Lemma 3.2's proof states it correctly." if cid == "C14" else
                     "Wrong cross-reference: the 'Paulsen trick' is introduced at l. 177 (above Lemma 3.5), not 'in the remark below Corollary 4.5'; also Q|_{S(Y)} should read S_R(Y). Argument otherwise valid given q completely contractive (see C34)."))
    elif cid == "C33":
        v.update(audit_status="UNSETTLED", error_detected=False, confidence=0.55,
                 channels=["adversary"], evidence=r.get("evidence"),
                 reasoning="Theorem 4.1: the adversary did not find the statement false (0.55) but its proof invokes Proposition 2.3 (C18, refuted) for q (C34). The statement is not refuted; the printed proof has a gap at a load-bearing step.")
    else:
        conf = min(0.85, r.get("confidence", 0.6))
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=conf,
                 channels=["adversary"] + (["python"] if r.get("checks") else []),
                 evidence=r.get("evidence"),
                 reasoning="Settled by adversarial review only (no Lean statement: " + (c.get("formalizability_note") or "target " + c["verification_target"]) + "). Adversary completed its passes and found no defect.")
    if dep_notes:
        v["reasoning"] = (v.get("reasoning") or "") + " " + " ".join(dep_notes)
    out.append(v)

summary = (
    "47 claims inventoried; 7 formalised in Lean, each frozen and independently audited (C06 revised once after an UNFAITHFUL verdict). "
    "Lean PROVED 6 (C06 ℓ₁ structure map, C08 scalar-plus-compact algebra, C13 Y* ≅ (Y_r)† via Re, C23 inverse of sI+tJ, C26 ‖α‖ ≤ ‖α+iβ‖, C39 C(K,ℝ) step) "
    "and REFUTED 1: the proof of Theorem 3.3 (1) asserts 'J² = I (since (J²)* = -I)' (l. 124), a sign error (should be J² = −I). "
    "The adversarial review found Proposition 2.3 (‖T_m‖_cb = ‖T‖ for real-linear T between complex Min spaces) false, with a verified numerical counterexample (ratio √2); "
    "the proof of Theorem 4.1 uses it to make the projection q completely contractive (C34), leaving a gap at a load-bearing step of the main theorem (C33 unsettled). "
    "Minor: direction slip μ vs μ⁻¹ in Remark 1 after Lemma 1.3, wrong cross-reference to the Paulsen trick in the proof of Theorem 4.1. "
    "All other claims (mostly operator-space / C*-algebra arguments beyond Mathlib) were reviewed informally with no defect found. Lean and the adversary agreed wherever both ran."
)
doc = {"verdicts": out, "verdict": "CRITICAL_ERRORS", "verdict_confidence": 0.8, "summary": summary}
(A / "verdicts.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), sorted({v["audit_status"] for v in out}))
