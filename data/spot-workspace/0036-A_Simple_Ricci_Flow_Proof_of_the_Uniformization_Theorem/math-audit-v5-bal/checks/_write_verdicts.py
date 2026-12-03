"""Assemble audit/verdicts.json from the adversary reviews and confirmed Lean statuses."""
from __future__ import annotations

import json
from pathlib import Path

AUDIT = Path(__file__).resolve().parent.parent / "audit"

reviews = {}
for b in "ABC":
    for r in json.loads((AUDIT / f"adversary_{b}.json").read_text(encoding="utf-8"))["reviews"]:
        reviews[r["claim_id"]] = r

audits = {}
for b in ("S1", "S2"):
    d = json.loads((AUDIT / f"statement_audit_{b}.json").read_text(encoding="utf-8"))
    for a in d.get("audits", d.get("claims", [])):
        audits[a["claim_id"]] = a

PROVED_OK = {
    "C03": "Lean proves both parts: every A in (0,4π) is a cap area 2π(1−cos ρ), and (2π sin ρ)² = 4πA − A².",
    "C05": "Lean proves (L/L̄)² ≥ (4πA−κA²)/(4πA−A²) from (2.3) and L̄² = 4πA − A².",
    "C07": "Lean proves (4πA−κA²)/(4πA−A²) < 1 for κ > 1, A ∈ (0,4π).",
    "C11": "Lean proves f(0) = 1/(1+e^{−C}) and d/dt log f = B(1−f) for f = 1/(1+e^{−Bt−C}).",
    "C15": "Lean proves E > 0 and (4πA−κ0A²)/(4πA−A²) = 1/(1+E) for κ0 > 1, A ∈ (0,4π/κ0).",
    "C18": "Lean proves the rearrangement of the l. 93 inequality into (3.3).",
    "C19": "Lean proves B(A) ≥ 2 on (0,4π).",
    "C20": "Lean proves that (3.3) for all sufficiently small A implies (κT−1)/(κ0−1) ≤ e^{−2T}. The derivation step itself is valid; "
           "note that its hypothesis (C17) is false whenever κ(T) > 1.",
}

REFUTED = {
    "C17": dict(
        severity="critical",
        category="invalid proof step / misuse of asymptotic tightness",
        quote="since the inequality (2.4) is tight for \\( A \\to 0 \\), we can choose \\( A \\) sufficiently small such that",
        evidence=(
            "Lean proves `¬ claim` at κ(0) = κ(T) = 2, T = 1: the inequality "
            "$\\frac{4\\pi A-\\kappa(T)A^2}{4\\pi A-A^2} \\ge \\frac{1}{1+e^{-BT-C}}$ fails for every $A\\in(0,1)$, "
            "so it is not true for sufficiently small $A$. Asymptotically $1-\\text{LB} \\approx (\\kappa(T)-1)A/4\\pi$ while "
            "$1-f_T \\approx e^{-B(A)T}(\\kappa(0)-1)A/4\\pi$ with $B(A)\\sim 4\\pi/A$, super-exponentially smaller. "
            "'(2.4) is tight as A → 0' holds only to first order and cannot produce this inequality; it fails for every κ(T) > 1."
        ),
        reasoning=(
            "Statement audited FAITHFUL_WITH_DEVIATIONS (κ0 > 1 implicit; 'sufficiently small' read as eventually as A → 0+, "
            "which the proof needs since it then lets A → 0). Lean REFUTED; the adversary (Python, grid + asymptotics) agrees. "
            "Since the inequality fails for every κ(T) > 1, i.e. for every non-round metric, the contradiction in the proof of "
            "Theorem 3.2 is derived from a false step, not from the contradiction hypothesis. The proof of (3.2) collapses."
        ),
        conf=0.95,
    ),
    "C08": dict(
        severity="minor",
        category="wrong asymptotic expansion",
        quote=None,
        evidence=(
            "Lean proves `¬ claim` at κ = 1: for small A the difference "
            "$\\sqrt{4\\pi A-A^2}-\\sqrt{4\\pi A-A^3/(4\\sqrt\\pi)}$ exceeds $A^2$ in absolute value, so it is not $o(A^2)$. "
            "The correct expansion is $\\sqrt{4\\pi A}-\\frac{\\kappa}{4\\sqrt\\pi}A^{3/2}+O(A^{5/2})$ (Andrews–Bryan); "
            "the paper placed the correction inside the square root."
        ),
        reasoning=(
            "Statement audited FAITHFUL_WITH_DEVIATIONS (κ ≥ 1). Lean REFUTED, adversary Python agrees "
            "(ratio ≈ −1410 at A = 1e−8). Minor: the remark is not used in the argument."
        ),
        conf=0.93,
    ),
}

INFORMAL = {
    "C01": ("REVIEWED_OK", None, None),
    "C02": ("REVIEWED_OK", None, None),
    "C04": ("REVIEWED_OK", None, None),
    "C06": ("REVIEWED_OK", None, None),
    "C21": ("REVIEWED_OK", None, None),
    "C09": ("REVIEWED_ERROR", "minor", 0.70),
    "C10": ("REVIEWED_ERROR", "critical", 0.85),
    "C12": ("REVIEWED_ERROR", "critical", 0.85),
    "C13": ("REVIEWED_ERROR", "critical", 0.85),
    "C14": ("REVIEWED_ERROR", "critical", 0.85),
    "C16": ("REVIEWED_ERROR", "critical", 0.80),
}

DEP_NOTES = {
    "C14": "Rests on C17 (Lean-refuted) and on Prop 3.1 as used at l. 91 (C10/C16, reviewed error).",
    "C13": "Rests on C14 ((3.2), counterexample at small t) and C17 (Lean-refuted). Theorem 3.2 is a known true theorem "
           "(Hamilton, Chow), but this proof does not establish it.",
    "C21": "Conditional on (3.2) (C14), which is not established.",
    "C16": "Rests on C10 (Proposition 3.1, reviewed error).",
}


def deviations(cid):
    a = audits.get(cid, {})
    d = a.get("deviations") or []
    return [x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in d]


verdicts = []
claims = json.loads((AUDIT / "claims.json").read_text(encoding="utf-8"))["claims"]
for c in claims:
    cid = c["claim_id"]
    r = reviews.get(cid, {})
    v = dict(claim_id=cid, informal_review=r, deviations=deviations(cid), missing_hypothesis=None,
             checks=r.get("checks") or [])
    if cid in PROVED_OK:
        v.update(audit_status="PROVED", error_detected=False, confidence=0.96, severity=None, category=None,
                 exact_quote=None, evidence=PROVED_OK[cid],
                 reasoning="Lean PASSED (standard axioms) on a statement the independent auditor found faithful; "
                           "adversary found no defect. " + PROVED_OK[cid],
                 channels=["lean", "adversary", "python"], refutation_basis=None)
    elif cid in REFUTED:
        x = REFUTED[cid]
        v.update(audit_status="REFUTED", error_detected=True, confidence=x["conf"], severity=x["severity"],
                 category=x["category"], exact_quote=x["quote"] or r.get("exact_quote"),
                 evidence=x["evidence"], reasoning=x["reasoning"],
                 channels=["lean", "adversary", "python"], refutation_basis="lean")
    else:
        status, sev, conf = INFORMAL[cid]
        err = status == "REVIEWED_ERROR"
        reasoning = "Adversarial informal review (no Lean statement: " + (c.get("formalizability_note") or "") + "). " + (
            r.get("evidence") or "")[:1500]
        if cid in DEP_NOTES:
            reasoning += " " + DEP_NOTES[cid]
        v.update(audit_status=status, error_detected=err,
                 confidence=min(conf if conf is not None else r.get("confidence", 0.6), 0.85),
                 severity=sev, category=r.get("category") if err else None,
                 exact_quote=r.get("exact_quote") if err else None,
                 evidence=r.get("evidence"), reasoning=reasoning,
                 channels=["adversary", "python"] if r.get("checks") else ["adversary"],
                 refutation_basis="informal" if err else None)
    verdicts.append(v)

out = dict(
    verdicts=verdicts,
    verdict="CRITICAL_ERRORS",
    verdict_confidence=0.92,
    summary=(
        "21 claims; 10 formalised, all 10 statements passed the independent audit. Lean PROVED 8 (the algebraic and "
        "analytic steps C03, C05, C07, C11, C15, C18, C19, C20) and REFUTED 2. C17 (l. 91–93) is critical: 'since (2.4) "
        "is tight for A → 0, we can choose A sufficiently small such that …' is false for every κ(T) > 1. Lean refutes "
        "it at κ(0)=κ(T)=2, T=1. Tightness holds only to first order, 1−LB ~ (κ(T)−1)A/4π, while 1−f_T is "
        "super-exponentially small because B(A) ~ 4π/A. The contradiction proving (3.2) therefore comes from a false step. "
        "The argument also proves too much: since B(A) → ∞, it would give κ(T) ≤ 1 for all T > 0. "
        "C08 (Remark 2.2, unused later): the expansion is wrong, and Lean refutes it. "
        "The adversarial review independently finds: (3.2) itself is false at small t, because at a degenerate curvature "
        "maximum dκ/dt = 2κ(κ−1) > 0; Proposition 3.1 / the maximum-principle step uses a comparison function with "
        "A-dependent B, C that is never shown to be a subsolution of (2.5), and the version used at l. 91 is incompatible "
        "with small-disk asymptotics; (2.5) is stated as an exact PDE, whereas Hamilton's result holds only in a barrier "
        "sense. Theorem 3.2 is a known true theorem, but this paper's proof of it does not hold. Lean and the adversary "
        "agree on every formalised claim."
    ),
)
(AUDIT / "verdicts.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(verdicts))
