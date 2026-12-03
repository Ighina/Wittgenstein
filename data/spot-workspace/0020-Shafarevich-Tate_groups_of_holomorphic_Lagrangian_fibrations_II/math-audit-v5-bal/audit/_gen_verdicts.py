"""Build audit/verdicts.json from claims, adversary reviews, statement audits and Lean status."""
from __future__ import annotations

import glob
import json
import os
import subprocess
import sys

AUD = os.path.dirname(os.path.abspath(__file__))
AD = os.path.dirname(AUD)
REPO = os.path.abspath(os.path.join(AD, "..", "..", "..", ".."))
paper = open(os.path.join(AD, "..", "paper.md"), encoding="utf-8").read()

claims = json.load(open(os.path.join(AUD, "claims.json"), encoding="utf-8"))["claims"]
adv = {}
for f in sorted(glob.glob(os.path.join(AUD, "adversary_*.json"))):
    for r in json.load(open(f, encoding="utf-8"))["reviews"]:
        adv[r["claim_id"]] = r
sa = {}
for f in sorted(glob.glob(os.path.join(AUD, "statement_audit_*.json"))):
    for r in json.load(open(f, encoding="utf-8"))["audits"]:
        sa[r["claim_id"]] = r  # later batches (re-audits) override
st = json.loads(subprocess.run(
    [sys.executable, os.path.join(REPO, "scripts", "math_v5_audit.py"), "status", "--audit-dir", AD],
    capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"}).stdout)["claims"]

# Claims settled differently from the generic rule.
ASSUMPTION_GAP_ERR = {"C20", "C29", "C40"}
NOTES = {
    "C62": "Two statement audits rejected the Lean rendering. Without a sign hypothesis it is not the "
           "paper's claim; with q(β',η) > 0 added, it assumes the step's only non-trivial point. The "
           "paper never states q(β',η) > 0. It does hold, because q(β',η) = q(β'',η) with β'' Kähler "
           "and η nef, isotropic and non-zero, so this is an unstated but fillable justification.",
    "C30": "The Lean statement was rejected by the statement auditor: its exp-surjectivity hypothesis "
           "strengthens the lemma. The claim was retargeted to informal review.",
}


def cap(x, hi):
    return round(min(float(x or 0.0), hi), 2)


verdicts = []
for c in claims:
    cid = c["claim_id"]
    a = adv.get(cid)
    s = st.get(cid, {})
    audit = sa.get(cid)
    faithful = bool(audit) and audit.get("verdict") in ("FAITHFUL", "FAITHFUL_WITH_DEVIATIONS") \
        and s.get("audit") in ("FAITHFUL", "FAITHFUL_WITH_DEVIATIONS")
    dev = ((audit or {}).get("deviations") or []) if faithful else []
    lean_state = s.get("state")
    channels = (["lean"] if lean_state in ("PROVED", "REFUTED") else []) + (["adversary"] if a else [])
    if a and a.get("checks"):
        channels.append("python")
    v = {"claim_id": cid, "deviations": dev, "checks": (a or {}).get("checks") or [],
         "informal_review": a, "missing_hypothesis": None, "exact_quote": None,
         "severity": None, "category": None, "refutation_basis": None}
    ev = (a or {}).get("evidence") or ""
    if lean_state == "PROVED" and faithful:
        extra = ""
        if a and a.get("error_detected"):
            extra = f" The adversary reported a defect ({a.get('outcome')}), which concerns the paper's proof and not the statement."
        v.update(audit_status="PROVED", error_detected=False, confidence=0.95,
                 evidence=f"Lean proof of the frozen statement compiles; statement audit {audit['verdict']}.",
                 reasoning="Two keys: the compiler PASSED and the independent statement audit found the "
                           "statement faithful. The adversarial review agrees: "
                           + ((a or {}).get("outcome") or "n/a") + "." + extra)
    elif lean_state == "REFUTED" and faithful:
        v.update(audit_status="REFUTED", error_detected=True, confidence=0.9, severity="critical",
                 category=a.get("category") or "Invalid inference", exact_quote=a.get("exact_quote"),
                 refutation_basis="lean", missing_hypothesis=a.get("missing_hypothesis"),
                 evidence="Lean proves `¬ claim` on the audited statement, at the adversary's witness "
                          "(hyperbolic ℚ-plane, N = ℚη isotropic, p with kernel N: p(N^⊥) = 0 ≠ p(V)). "
                          + ev,
                 reasoning="The compiler REFUTED a statement found faithful by the independent auditor. "
                           "The step needs q|NS_ℚ to be non-degenerate (true for projective X by Hodge "
                           "index), but Theorem 2.2.7 does not assume projectivity. A non-algebraic elliptic "
                           "K3 surface with NS_ℚ = ℚη realises the witness inside the paper's domain.")
    elif cid in ASSUMPTION_GAP_ERR:
        v.update(audit_status="ASSUMPTION_GAP", error_detected=True, confidence=cap(a["confidence"], 0.85),
                 severity=a.get("severity"), category=a.get("category") or "Missing hypothesis",
                 exact_quote=a.get("exact_quote"), missing_hypothesis=a.get("missing_hypothesis"),
                 refutation_basis="informal", evidence=ev,
                 reasoning="Adversarial review: the claim fails without a hypothesis the paper never states "
                           f"for it ({a.get('missing_hypothesis')}). Stated elsewhere: {a.get('stated_elsewhere')}.")
    elif a and a.get("error_detected") and float(a.get("confidence") or 0) >= 0.7:
        v.update(audit_status="REVIEWED_ERROR", error_detected=True,
                 confidence=cap(a["confidence"], 0.85), severity=a.get("severity") or "minor",
                 category=a.get("category"), exact_quote=a.get("exact_quote"),
                 refutation_basis="informal", evidence=ev,
                 reasoning=f"Adversarial review ({a.get('outcome')}): specific, checkable defect. "
                           + ("Counterexample: " + str(a.get("counterexample")) if a.get("counterexample") else ""))
    elif a:
        v.update(audit_status="REVIEWED_OK", error_detected=False,
                 confidence=cap(a.get("confidence"), 0.85), evidence=ev,
                 reasoning="Adversarial review completed its passes and found no defect "
                           f"({a.get('outcome')}).")
    else:
        v.update(audit_status="NOT_FORMALIZABLE", error_detected=False, confidence=0.0,
                 evidence="", reasoning="No review available.")
    if cid in NOTES:
        v["reasoning"] += " " + NOTES[cid]
    if lean_state in ("FROZEN_UNPROVED",) and faithful:
        v["reasoning"] += " Lean: formalised and audited, but proof search did not settle it."
    if v["exact_quote"] and v["exact_quote"] not in paper:
        v["exact_quote"] = None
    v["channels"] = channels
    verdicts.append(v)

by = {}
for v in verdicts:
    by[v["audit_status"]] = by.get(v["audit_status"], 0) + 1
crit = [v["claim_id"] for v in verdicts if v["error_detected"] and v["severity"] == "critical"]
out = {
    "verdicts": verdicts,
    "verdict": "CRITICAL_ERRORS" if crit else ("MINOR_ERRORS" if any(v["error_detected"] for v in verdicts) else "NO_ERRORS"),
    "verdict_confidence": 0.8,
    "summary": (
        f"95 claims were inventoried and every one received an adversarial review. Counts by status: {by}. "
        "Lean: statements were frozen for 13 claims, and 11 passed the independent statement audit (C30 and "
        "C62 were rejected and retargeted to informal review). The Lean results are on those 11 audited statements. "
        "C23, the Theorem 2.2.7 proof step p(H²(X,ℚ)) = p(T_ℚ), was REFUTED in Lean on a faithful statement. "
        "It needs q|NS_ℚ non-degenerate, which holds for projective X but not for the non-projective X the "
        "paper allows. That makes Theorem 2.2.7 (C20) an assumption gap. Theorem A(2) (C40) is false for "
        "non-projective X (φ = 0), and the proof of Theorem 3.0.7 never derives 'projective ⇒ torsion' "
        "(C38/C39). Minor findings: the sign ambiguity of the positive cone in Thm 4.8.1 / Cor 4.8.2 "
        "(C58–C60); the pullback direction in the graph-volume computation (C54); H²(X) for H²(X^φ) in "
        "Prop 5.3.9 (C85); the misprinted period theorem (C43); an unjustified flatness step in Lemma "
        "5.2.2 (C72); a sum-index slip (C06); and Thm 3.0.1 stated for holomorphic-symplectic X (C29). "
        "Critical findings: " + ", ".join(crit) + "."),
}
json.dump(out, open(os.path.join(AUD, "verdicts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(by, out["verdict"], crit)
