"""Builds audit/verdicts.json from the adversary reviews plus orchestrator adjudication."""
import glob
import json
import sys
from pathlib import Path

AUD = Path(__file__).resolve().parent.parent / "audit"
PAPER = (AUD.parent.parent / "paper.md").read_text(encoding="utf-8")
claims = json.loads((AUD / "claims.json").read_text(encoding="utf-8"))["claims"]
rev = {}
for f in sorted(glob.glob(str(AUD / "adversary_*.json"))):
    for r in json.loads(Path(f).read_text(encoding="utf-8"))["reviews"]:
        rev[r["claim_id"]] = r

C28_STATUS = sys.argv[1] if len(sys.argv) > 1 else "UNSETTLED"

SUBSTEP = {"C20", "C23", "C30", "C33", "C35"}
OVR = {
    "C01": dict(audit_status="REFUTED", error_detected=True, confidence=0.85, severity="minor",
                category="wrong index constant", refutation_basis="python",
                channels=["adversary", "python"],
                reasoning=("Adversary computed exactly on X = P^1 (checks/C01_index_sum_P1.py): with the "
                           "paper's own eq. (1) and the l. 31 component identities, [Δ_(3)] is the sum of the "
                           "components with i+j+k = 4 = 4d, while the displayed sum over i+j+k = 2d vanishes "
                           "(projectors are orthogonal idempotents), so the display is false whichever way "
                           "correspondences act. Orchestrator check: π_k∘Δ_3∘(π_i⊗π_j) = (π_{2d-i}×π_{2d-j}×π_k)_*Δ_3, "
                           "and i+j=k gives index sum 4d (Shen–Vial). Not formalizable in Lean (no Chow motives), "
                           "so the basis is the exact Python computation. The error does not propagate: §2 uses "
                           "only the multiplicativity property itself.")),
    "C24": dict(audit_status="REVIEWED_ERROR", severity="minor"),
    "C25": dict(audit_status="REVIEWED_ERROR", severity="minor"),
    "C40": dict(audit_status="REVIEWED_ERROR", severity="minor"),
    "C41": dict(audit_status="UNSETTLED", error_detected=False,
                reasoning=("Adversary found that Table 4 numerators expand to coefficients with mixed signs within "
                           "one degree (e.g. h_(4) t^5: L^3 − 2L^5), impossible for classes of MHS under either sign "
                           "convention, but at confidence 0.65 (below the 0.7 threshold), since the convention text "
                           "in §4.2 is truncated. Same issue as C40. Left unsettled.")),
    "C38": dict(audit_status="REVIEWED_ERROR", error_detected=True, confidence=0.7, severity="minor",
                category="overstatement contradicted by own table",
                exact_quote=r"However, \(h_\lambda\) is genuinely a rational function for \(|\lambda| \geq 4\)",
                refutation_basis="informal", channels=["adversary", "lean-statement-audit"],
                evidence=("Table 4 lists $h_\\lambda (1-Lt)(1+Lt) = 0$ for $\\lambda = (2,1^2), (1^4), (2,1^3), (1^5)$, "
                          "so $h_\\lambda = 0$ is a polynomial for these $|\\lambda| \\ge 4$. The eight nonzero numerators are "
                          "not divisible by $1 - L^2t^2$ (evaluation at $L=t=1$ is nonzero), so those $h_\\lambda$ are genuinely rational."),
                reasoning=("Literal claim 'h_λ genuinely rational for |λ| ≥ 4' contradicts the paper's own Table 4 "
                           "zero rows. The adversary read it charitably as 'in general' (NO_DEFECT, 0.6); both "
                           "statement audits (S1, S2) independently noted the zero rows falsify the literal claim. "
                           "Two Lean statements were rejected (weakened / vacuous: h_λ undefined beyond Table 4), so "
                           "no Lean certificate. Orchestrator: wording-level overstatement, minor.")),
}


def sev_ok(q):
    return q if (q and q in PAPER) else None


V = []
for c in claims:
    cid = c["claim_id"]
    r = rev.get(cid, {})
    out = r.get("outcome")
    v = dict(claim_id=cid, informal_review=r, checks=r.get("checks") or [], deviations=[],
             missing_hypothesis=None, channels=["adversary"], refutation_basis=None)
    if out in ("PROOF_DEFECT", "COUNTEREXAMPLE") and (r.get("confidence") or 0) >= 0.7:
        v.update(audit_status="REVIEWED_ERROR", error_detected=True,
                 confidence=min(r["confidence"], 0.85), severity=r.get("severity") or "minor",
                 category=r.get("category"), exact_quote=sev_ok(r.get("exact_quote")),
                 evidence=r.get("evidence"), refutation_basis="informal",
                 reasoning="Adversarial review found a specific defect: " + (r.get("evidence") or "")[:600])
    elif out == "NO_DEFECT_FOUND":
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=min(r["confidence"], 0.85),
                 severity=None, category=None, exact_quote=None, evidence=r.get("evidence"),
                 reasoning="Adversarial review completed its passes and found no defect.")
    else:
        v.update(audit_status="UNSETTLED", error_detected=False, confidence=r.get("confidence") or 0.0,
                 severity=None, category=None, exact_quote=None, evidence=r.get("evidence"),
                 reasoning="Adversary inconclusive.")
    if cid in SUBSTEP:
        v["reasoning"] += (" A Lean statement of the arithmetic core was frozen but rejected by the statement "
                           "auditor as SUB_STEP (cohomology not formalizable); no proof search was run on it.")
    if cid == "C21":
        v["reasoning"] += " Literal failure at λ=(0,0) is excluded by 'λ ≠ 0' stated in §3.2 (l. 123): not a finding."
    if cid == "C28":
        if C28_STATUS in ("PROVED", "REFUTED"):
            v.update(audit_status=C28_STATUS, error_detected=(C28_STATUS == "REFUTED"),
                     confidence=0.95, channels=["lean", "adversary"],
                     refutation_basis="lean" if C28_STATUS == "REFUTED" else None,
                     deviations=["s_k rendered by the classical cusp-form dimension formula (cuspDim)",
                                 "'smallest' read in weight order a+b"],
                     reasoning=f"Lean {C28_STATUS} on a statement the auditor judged FAITHFUL_WITH_DEVIATIONS; "
                               "adversary's exhaustive enumeration agrees (only (11,1)).")
        else:
            v["reasoning"] += " Lean statement audited faithful, but the proof attempt did not settle it."
    if cid in OVR:
        v.update(OVR[cid])
    if v.get("exact_quote") and v["exact_quote"] not in PAPER:
        v["exact_quote"] = None
    V.append(v)

doc = dict(
    verdicts=V,
    verdict="MINOR_ERRORS",
    verdict_confidence=0.75,
    summary=("41 claims from a heavily cited algebraic-geometry paper; only one claim (C28, §3.11 'smallest "
             "ambiguous (a,b) = (11,1)') admitted a faithful Lean statement. Six further Lean statements were "
             "frozen and rejected by the independent auditor (five as arithmetic sub-steps of cohomological "
             "claims, C38 twice), so they were settled informally. Findings: C01 the multiplicativity criterion "
             "sums over i+j+k = 2d where the paper's own curve case and Shen–Vial require 4d (exact P^1 "
             "computation); C24/C25 stalk-dimension and 'isomorphism' slips in the boundary-stalk arguments of "
             "§3.9–3.10 that do not break the results; C38 'genuinely rational for |λ|≥4' contradicted by the "
             "zero rows of Table 4; C40 Table 3 coefficients (−Lt, −L^5t^6) incompatible with h_λ = Σ[H^i]t^i "
             "(H^1(H_{g,n}) = 0). The main computations (Thm 3.8, Thm 3.13, Rem 3.19, 3.17) reproduce exactly "
             "under the paper's Gysin bookkeeping; the Hodge-theoretic splitting theorems rest on cited machinery "
             "and were reviewed informally. Twist notation slips in §3.9/3.11 noted (typo-level)."),
)
(AUD / "verdicts.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote verdicts", len(V), "C28:", C28_STATUS)
