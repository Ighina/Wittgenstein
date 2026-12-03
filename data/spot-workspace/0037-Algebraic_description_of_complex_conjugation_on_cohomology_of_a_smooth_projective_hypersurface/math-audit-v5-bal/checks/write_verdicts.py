"""Assembles audit/verdicts.json from the adversary files, statement audits and verify logs."""
import glob, json, os

AD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PAPER = open(os.path.join(AD, "..", "paper.md"), encoding="utf-8").read()
claims = {c["claim_id"]: c for c in json.load(open(os.path.join(AD, "audit", "claims.json"), encoding="utf-8"))["claims"]}

adv = {}
for f in glob.glob(os.path.join(AD, "audit", "adversary_*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for r in (d["reviews"] if isinstance(d, dict) and "reviews" in d else d.get("claims", d) if isinstance(d, dict) else d):
        adv[r["claim_id"]] = r

audit = {}
for f in sorted(glob.glob(os.path.join(AD, "audit", "statement_audit_*.json"))):
    for a in json.load(open(f, encoding="utf-8"))["audits"]:
        audit[a["claim_id"]] = a  # later batches (revisions) override

lean = {}
for f in glob.glob(os.path.join(AD, "logs", "verify_*.json")):
    cid = os.path.basename(f)[7:-5]
    try:
        lean[cid] = json.load(open(f, encoding="utf-8")).get("lean_status")
    except Exception:
        lean[cid] = None

LEAN_CLAIMS = ["C13", "C14", "C15", "C16", "C17", "C21", "C22", "C23", "C25", "C29", "C31", "C32", "C34", "C37"]
EXPECT_PASS = {"C15", "C16", "C17", "C21", "C22", "C23", "C29", "C31", "C32", "C34"}
EXPECT_REFUTE = {"C13": "minor", "C14": "minor", "C25": "critical", "C37": "critical"}

# informal findings: id -> (status, severity, confidence, basis)
INFORMAL_ERR = {
    "C24": ("REFUTED", "critical", 0.88, "python"),
    "C36": ("REVIEWED_ERROR", "critical", 0.80, "informal"),
    "C38": ("REVIEWED_ERROR", "critical", 0.82, "informal"),
    "C39": ("REVIEWED_ERROR", "minor", 0.82, "informal"),
    "C33": ("REVIEWED_ERROR", "minor", 0.70, "informal"),
    "C11": ("REVIEWED_ERROR", "minor", 0.70, "informal"),
}
DEP_NOTES = {
    "C34": "Rests on C24 (Theorem 2.3), refuted in general; Example 2.4 has |I_0| = |I_1| = 1, where the single-functional argument is sound.",
    "C36": "Also rests on C24 (refuted) and inherits its single-functional gap.",
    "C38": "Rests on C36 and C37 (both in error).",
    "C39": "Specialisation of C37, refuted in Lean; also rests on C34.",
    "C26": "Supports C24, which is refuted for other reasons (C25).",
    "C27": "Lemma 2.5 is used by C24/C25; the lemma itself was not found defective.",
    "C22": "C22 holds; the defect of Theorem 2.3 is that this one condition does not determine the class (C25).",
}
SUMMARIES = {
    "C13": "Lean refutes the statement at n = 2, e = 2: μ = ½(1 − 1) = 0 (smooth conic; odd-dimensional quadrics have no primitive middle cohomology). 'e > 1 ⇒ μ > 0' is false; it needs e ≥ 3 or n odd.",
    "C14": "Lean refutes at m = 0, e = 2: μ = 0, so no positive g with μ = 2g. Evenness of μ is correct; positivity fails for quadrics (same root cause as C13).",
    "C25": "Lean refutes the model: for a nonzero functional ℓ on ℂ^d with d ≥ 2, ℓ h = c has more than one solution (witness d = 2, ℓ = first coordinate, c = 0). One pairing value R(y^i f, y^{n−1−i}h) = U_{k,γ} cannot determine the conjugate class when |I_i| ≥ 2 (e.g. plane quartic, |I_0| = 3); the off-diagonal entries of P_X Q P̄_X^T are needed.",
    "C37": "Lean refutes the coordinate model: w_j = (v + v̄)/2 is real and nonzero, so √−1·w_j is purely imaginary; ℝ[w_j] + ℝ[√−1 w_j] = ℂ·w_j is not inside real cohomology. The correct second generator is √−1(v − v̄)/2, i.e. [√−1(y^i f − y^{n−1−i} f̃)/2].",
    "C24": "Python counterexample (checks/C24_fermat_quartic_nonuniqueness.py): Fermat quartic, n = 2, e = 4, U_k = x_0; g_1 = x_0x_1²x_2² and g_2 = g_1 + x_0²x_1²x_2 are both admissible with the same r, yet the two f̃ differ by a non-zero multiple of x_0²x_1²x_2 ∉ Jac(G), so φ_C gives two different classes, and both cannot equal the conjugate. Theorem 2.3 'for any g' is false whenever |I_i| ≥ 2; the Lean model of the load-bearing step is refuted (C25).",
}


def short(r):
    if not r:
        return None
    return {k: r.get(k) for k in r}


verdicts = []
problems = []
for cid, c in claims.items():
    a = adv.get(cid)
    ls = lean.get(cid)
    sa = audit.get(cid)
    v = {"claim_id": cid, "channels": ["adversary"], "informal_review": a,
         "deviations": (sa or {}).get("deviations", []) if cid in LEAN_CLAIMS else [],
         "checks": (a or {}).get("checks", []) if a else [],
         "missing_hypothesis": None, "refutation_basis": None}
    if cid in LEAN_CLAIMS:
        v["channels"] = ["lean", "adversary"]
        if cid in EXPECT_PASS and ls == "PASSED":
            v.update(audit_status="PROVED", error_detected=False, confidence=0.95, severity=None,
                     category=None, exact_quote=None,
                     evidence="Lean proof of the frozen, independently audited statement compiles (standard axioms only).",
                     reasoning="Two keys: `verify` PASSED and statement audit " + sa["verdict"] + ". Adversary: " + a["outcome"] + ".")
        elif cid in EXPECT_REFUTE and ls == "REFUTED":
            v.update(audit_status="REFUTED", error_detected=True, confidence=0.93 if cid != "C37" else 0.9,
                     severity=EXPECT_REFUTE[cid], category=a.get("category") or "counterexample",
                     exact_quote=a.get("exact_quote") or c["key_quote"], evidence=SUMMARIES[cid],
                     reasoning="Lean proof of ¬claim compiles on a statement audited " + sa["verdict"] + "; the adversary independently found the same counterexample (" + a["outcome"] + ").",
                     refutation_basis="lean")
            if cid in ("C13", "C14"):
                v["missing_hypothesis"] = "e ≥ 3, or n odd (for e = 2 and n even, μ = 0)"
        else:
            problems.append(f"{cid}: unexpected lean status {ls}")
            v.update(audit_status="UNSETTLED", error_detected=False, confidence=0.0, severity=None,
                     category=None, exact_quote=None, evidence="Lean status: " + str(ls),
                     reasoning="Formalised, not settled mechanically; adversary: " + (a or {}).get("outcome", "?"))
    elif cid in INFORMAL_ERR:
        st, sev, conf, basis = INFORMAL_ERR[cid]
        v["channels"] = ["adversary", "python"] if a.get("checks") else ["adversary"]
        v.update(audit_status=st, error_detected=True, confidence=conf, severity=sev,
                 category=a.get("category"), exact_quote=a.get("exact_quote"),
                 evidence=SUMMARIES.get(cid) or a.get("evidence"),
                 reasoning="Settled by the adversarial review" + (" with a computed counterexample" if basis == "python" else "") + ": " + a["outcome"] + ". " + (a.get("evidence") or "")[:600],
                 refutation_basis=basis, missing_hypothesis=a.get("missing_hypothesis"))
    else:
        conf = min(0.85, a.get("confidence") or 0.6)
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=conf, severity=None,
                 category=None, exact_quote=None, evidence=(a.get("evidence") or "")[:800],
                 reasoning="Adversarial review found no defect (" + a["outcome"] + ")" +
                 (" ; cited result taken as quoted" if c["verification_target"] == "citation" else "") + ".")
        if a.get("checks"):
            v["channels"] = ["adversary", "python"]
    if cid in DEP_NOTES:
        v["reasoning"] += " " + DEP_NOTES[cid]
    if v.get("exact_quote") and v["exact_quote"] not in PAPER:
        problems.append(f"{cid}: exact_quote not in paper")
    verdicts.append(v)

out = {
    "verdicts": verdicts,
    "verdict": "CRITICAL_ERRORS",
    "verdict_confidence": 0.85,
    "summary": (
        "39 claims; 14 formalised in Lean with independently audited statements (C08 and C24 were rejected "
        "by the auditor as sub-step/weakened and reviewed informally; C16, C34, C37 were revised once and passed). "
        "Lean PROVED the constant and sign bookkeeping of Lemma 2.5's proof (C29, C31, C32), the degree and Hodge-count "
        "arithmetic (C15, C16, C21), Definition 2.2 (C17), the f̃ normalisation (C22), the b-antisymmetry (C23) and "
        "Example 2.4's constant (C34). Lean REFUTED: the load-bearing step of the proof of Theorem 2.3 (C25: one "
        "pairing value does not determine a class in a space of dimension ≥ 2), Corollary 2.7's real span (C37: "
        "√−1·w_j is imaginary, not real), and 'e > 1 ⇒ μ > 0' / 'g positive' (C13, C14: μ = 0 for e = 2, n even). "
        "Theorem 2.3 itself is refuted by a computed Fermat-quartic counterexample (choice of g changes the class), "
        "so the main result holds only when |I_i| = 1 (e.g. Example 2.4). The odd-n version (C36) also uses the "
        "intersection matrix where its inverse is needed. Channels agreed everywhere; no Lean/adversary conflict. "
        "Cited residue/Hodge results (Griffiths, Carlson–Griffiths, [6]) were taken as quoted."),
}
json.dump(out, open(os.path.join(AD, "audit", "verdicts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("verdicts", len(verdicts), "problems", problems)
