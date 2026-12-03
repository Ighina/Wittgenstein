"""Builds audit/verdicts.json from the adversary reviews, statement audits and Lean results."""
import json, glob, pathlib

AUD = pathlib.Path(__file__).resolve().parent.parent / "audit"
rev = {}
for f in sorted(AUD.glob("adversary_*.json")):
    for r in json.loads(f.read_text(encoding="utf-8"))["reviews"]:
        rev[r["claim_id"]] = r
sa = {}
for f in sorted(AUD.glob("statement_audit_*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    for r in d.get("audits", d.get("results", [])):
        sa[r["claim_id"]] = r  # later files (S3) override earlier versions
claims = json.loads((AUD / "claims.json").read_text(encoding="utf-8"))["claims"]
deps = {c["claim_id"]: c["depends_on"] for c in claims}

def devs(cid):
    d = sa.get(cid, {}).get("deviations")
    if d is None:
        return []
    if isinstance(d, str):
        try:
            d = json.loads(d.replace("'", '"'))
        except Exception:
            return [d]
    return d

LEAN_PROVED = {
    "C09": "Lean proof (Lagrange.sum_basis) of the frozen v2 statement; statement audit S3 FAITHFUL_WITH_DEVIATIONS.",
    "C11": "Lean proof (triangle inequality, ϰ ≥ 3/2); statement audit S2 FAITHFUL_WITH_DEVIATIONS.",
    "C12": "Lean proof (split sum at j, field_simp); statement audit S2 FAITHFUL_WITH_DEVIATIONS.",
    "C13": "Lean proof of both links of the chain at l. 239-240, including the paper's middle expression with δ_v/(2q) (each factor |a_j−a_i|/|x−a_i| ≥ 1−1/(2q), Bernoulli); statement audit S3 FAITHFUL_WITH_DEVIATIONS. The δ_v/(2q) vs δ_v/(2ϰ_v) mismatch is a presentational inconsistency, not an error: the stated inequality holds.",
}
LEAN_REFUTED = {
    "C08": dict(conf=0.96, sev="critical", cat="Counterexample",
        quote="only has prime factors of power 1, we have",
        ev="Lean proof of ¬claim (statement audit S1: FAITHFUL_WITH_DEVIATIONS, FULL_CLAIM). Family $a=1$, $b=3^{2^k}-1$, $c=3^{2^k}$: $a$ is squarefree, the triple is pairwise coprime, $2^{k+2}\\mid b$, so $r(abc)\\le 6b/2^{k+2}$ and $\\max/r(abc)\\ge 2^{k+1}/3\\to\\infty$. No absolute $C$ exists. A non-unit instance also exists ($2+3^{10}\\cdot109=23^5$, ratio ≈ 428). Theorem 1.6 is false."),
    "C21": dict(conf=0.93, sev="critical", cat="Counterexample",
        quote=None,
        ev="Lean proof of ¬claim (statement audit S2: FAITHFUL_WITH_DEVIATIONS). Over ℝ with $q=2$, $a=(0,1)$, $\\delta=1$, $x=10$, $x'=1000$: $\\prod_j|x'/(x-a_j)|_+\\approx 11111 > (2/\\delta)_+^2=4$. The bound drops the factor $|x'|_v$; the correct bound is $(2|x'|_v/\\delta_v)_+^q$, so the constant $c_v$ in (17) depends on $|x'|_v$ — and x′ is later built from x (C25/C26), which makes the O(1) in (18) non-uniform (C22)."),
}
PY_REFUTED = {
    "C06": (0.92, "critical", "Lean statement of the κ=ℚ instance was frozen but rejected by the statement auditor on scope (instance ≠ full theorem; auditor noted ¬claim would be a sound refutation); per the skill no proof search was run on it. Refutation rests on the adversary's Python check."),
    "C07": (0.90, "critical", "Same as C06: integers are simple numbers and N(x,∞)=0 for integers, so the C06 family refutes (12). Lean instance rejected on scope; Python basis."),
    "C10": (0.92, "critical", "Not formalisable in Mathlib (number-field heights). For any FIXED x′ (as the statement's quantifier order requires): κ=ℚ, S={∞}, q=2, a=(0,1), x=3^{2^k} — LHS of (14) exceeds RHS by ≥ (k+1)log2 − log3 while m(x′Q(x),∞)→0. If x′ may depend on x the statement is vacuous. Python basis."),
    "C28": (0.86, "minor", "Units (1+√2)^n of ℤ[√2] have archimedean ratio (1+√2)^{2n}; the unit theorem bounds the ratio only after multiplying by a suitable unit. Lean ℚ(√2) instance rejected on scope; Python basis. Minor in isolation (repairable by changing the generator up to a unit), but C29 fails independently."),
}
REV_ERR = {"C15": "minor", "C22": "critical", "C23": "critical", "C25": "critical",
           "C29": "critical", "C30": "critical", "C31": "critical"}
REFUTED_IDS = set(LEAN_REFUTED) | set(PY_REFUTED)

out = []
for c in claims:
    cid = c["claim_id"]
    r = rev.get(cid)
    v = {"claim_id": cid, "deviations": devs(cid), "informal_review": r,
         "checks": (r or {}).get("checks", []), "missing_hypothesis": None, "refutation_basis": None}
    risk = [d for d in deps[cid] if d in REFUTED_IDS]
    dep_note = (" Rests on " + ", ".join(risk) + " (refuted).") if risk else ""
    if cid in LEAN_PROVED:
        v.update(audit_status="PROVED", error_detected=False, confidence=0.96, severity=None, category=None,
                 exact_quote=None, evidence=LEAN_PROVED[cid], channels=["lean", "statement_audit", "adversary"],
                 reasoning=LEAN_PROVED[cid] + " Adversary: " + r["outcome"] + "." + dep_note)
    elif cid in LEAN_REFUTED:
        L = LEAN_REFUTED[cid]
        v.update(audit_status="REFUTED", error_detected=True, confidence=L["conf"], severity=L["sev"],
                 category=L["cat"], exact_quote=L["quote"] or r.get("exact_quote"), evidence=L["ev"],
                 channels=["lean", "statement_audit", "adversary", "python"], refutation_basis="lean",
                 reasoning="Compiling `theorem refuted : ¬ claim` (standard axioms only) on an independently audited statement; adversary found the same counterexample in Python." + dep_note)
    elif cid in PY_REFUTED:
        conf, sev, why = PY_REFUTED[cid]
        v.update(audit_status="REFUTED", error_detected=True, confidence=conf, severity=sev,
                 category="Counterexample" if sev == "critical" else r.get("category"),
                 exact_quote=r.get("exact_quote"), evidence=r.get("evidence"),
                 channels=["adversary", "python"], refutation_basis="python",
                 missing_hypothesis=r.get("missing_hypothesis"), reasoning=why + dep_note)
    elif cid in REV_ERR:
        v.update(audit_status="REVIEWED_ERROR", error_detected=True, confidence=min(r["confidence"], 0.85),
                 severity=REV_ERR[cid], category=r.get("category"), exact_quote=r.get("exact_quote"),
                 evidence=r.get("evidence"), channels=["adversary", "python"],
                 missing_hypothesis=r.get("missing_hypothesis"),
                 reasoning="Adversarial review found a specific, checkable defect (" + r["outcome"] + ")." + dep_note)
    else:
        note = ""
        if cid == "C01":
            note = (" Lean statement (archimedean case) frozen but rejected by the statement auditor as covering only part of the claim, "
                    "with an underspecified source (binary '|x|_v ∨ |a|_v' at l. 18 is undefined). Under the natural reading "
                    "max(1,|x|)·max(1,|a|) both bounds hold; under max(|x|,|a|) the lower bound fails — treated as a notation/conversion issue, not a finding.")
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=min(r["confidence"], 0.85) if cid != "C01" else 0.75,
                 severity=None, category=None, exact_quote=None, evidence=r.get("evidence"),
                 channels=["adversary"], reasoning="Adversarial review completed its passes and found no defect." + note + dep_note)
    out.append(v)

summary = ("34 claims inventoried; 10 formalised in Lean, 6 passed the independent statement audit (C09, C13 after one revision). "
           "Lean settled 6: PROVED C09 (partial fractions), C11, C12, C13 (the elementary estimates at l. 225-241 are correct); "
           "REFUTED C08 (Theorem 1.6 is false: a=1, b=3^{2^k}−1, c=3^{2^k}) and C21 (the bound at l. 378 drops |x′|_v). "
           "The κ=ℚ / ℚ(√2) instances of Theorems 1.4, 1.5 and the Dirichlet step (C06, C07, C28) were frozen but rejected by the auditor on scope "
           "(instances, not full claims), so their refutations rest on verified Python counterexamples: Theorems 1.4 and 1.5 fail for "
           "κ=ℚ, S={∞,2,3}, a=(0,1), x=3^{2^k}; Theorem 2.1 fails for any fixed x′. Root causes: x′ is constructed from the factorisation of x "
           "(C25/C26) although Theorem 2.1 fixes it before x, so the O(1) in (18) is not uniform (C21, C22) and the passage N → N̄ in (19) is unproved (C23); "
           "the proof of Theorem 1.4 ignores finite places of S (C29); the proof of Theorem 1.6 replaces N by N̄ at (21) (C31). "
           "No disagreement between Lean and the adversary on any claim.")
verd = {"verdicts": out, "verdict": "CRITICAL_ERRORS", "verdict_confidence": 0.95, "summary": summary}
(AUD / "verdicts.json").write_text(json.dumps(verd, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(out))
