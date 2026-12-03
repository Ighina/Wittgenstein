"""Builds audit/verdicts.json from the adversary reviews, prover reports and orchestrator decisions.
Usage: python build_verdicts.py '<json map claim_id -> lean status PASSED/REFUTED/FAILED>'"""
import json, glob, sys
from pathlib import Path

AUD = Path(__file__).resolve().parent.parent / "audit"
LEAN = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
claims = {c["claim_id"]: c for c in json.load(open(AUD / "claims.json", encoding="utf-8"))["claims"]}
adv = {}
for f in sorted(glob.glob(str(AUD / "adversary_*.json"))):
    for r in json.load(open(f, encoding="utf-8"))["reviews"]:
        adv[r["claim_id"]] = r
deviations = {}
for f in sorted(glob.glob(str(AUD / "statement_audit_*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    for a in d.get("audits", d.get("verdicts", [])):
        if a.get("verdict", "").startswith("FAITHFUL"):
            deviations[a["claim_id"]] = a.get("deviations", [])

# Orchestrator decisions for claims whose verdict is not the default mapping.
# (status, error, conf, severity, category, missing_hypothesis, basis, reasoning)
DEC = {
 "C03": ("REFUTED", True, 0.95, "critical", "Counterexample", None, "lean",
         "Paper claims that the unique-zero condition forces L to be univalent. False: S = ℂ∖{1/2,1}, 𝒮 = (2z−1)dz, L = z²−z has its only zero in S at o = 0, L' ≠ 0 on S, but L(1/4) = L(3/4) = −3/16 (also S = {|Im z| < 2π}, L = e^z − 1). Lean channel: see lean status. The rest of the paper (Lemma 2.11, harmonic measures, D(r) simply connected) needs L to be a biholomorphism of S onto a disc, which neither this condition nor Definition 2.5 guarantees."),
 "C04": ("ASSUMPTION_GAP", True, 0.8, "minor", "Missing hypothesis",
         "D^𝒮(r) relatively compact in S (equivalently L: S → {|w| < R^𝒮} biholomorphic)", "python",
         "Rests on C03 (refuted). Even with L univalent the claim fails: S = ℂ∖{1}, 𝒮 = dz is dz-exhausted in the sense of Def. 2.5, yet D(2) = {|z|<2}∖{1} is not simply connected. Excluded only by relative compactness of D(r), which the paper never states."),
 "C05": ("ASSUMPTION_GAP", True, 0.8, "minor", "Missing hypothesis",
         "D^𝒮(r) relatively compact in S (L proper onto its image disc)", "python",
         "S = ℂ∖{1}, 𝒮 = dz satisfies Defs 2.3–2.6 but C(1) is a circle minus a point, not a closed curve. Definition 2.5 (closures nested, union = S) does not imply relative compactness of D(r)."),
 "C06": ("ASSUMPTION_GAP", True, 0.8, "minor", "Missing hypothesis",
         "D^𝒮(r) relatively compact in S", "python",
         "Same missing hypothesis as C05: on S = ℂ∖[1,∞) with dz (R^𝒮 = ∞) C(r) is an open arc for r > 1; on ℂ∖{1/2,1} with L = z²−z, C(r) has two components for small r."),
 "C10": ("ASSUMPTION_GAP", True, 0.75, "critical", "Missing hypothesis",
         "D^𝒮(r) relatively compact in S / L univalent onto a disc", "informal",
         "The computation of Lemma 2.11 is correct when L maps D(r) biholomorphically onto {|w|<r} (adversary b2: normalisation checked). But for the 𝒮-exhausted surface S = ℂ∖{1/2,1}, L = z²−z of C03, D(r) for r < 1/4 has a second component (a punctured disc around 1) where (1/π)log(r/|L|) > 0 while the Green function with pole o vanishes; so the lemma is false under the paper's stated definitions and holds only with the unstated hypothesis. Every later formula (harmonic measure, (5)–(8), FMT, SMT) uses it."),
 "C25": ("REFUTED", True, 0.9, "critical", "Counterexample", None, "python",
         "Lemma 3.6 is false as stated. S = ℂ, 𝒮 = dz, metric e^{−2|z|²}|dz|², k = e^{2|z|²} > 0, γ = 1: E_k(r) = e^{2r²} while the right-hand side is e^{r²}·poly(r), so the inequality fails for all large r (a set of infinite γ-measure) for every δ > 0 (checks/C25_counterexample.py). Root cause C26: the co-area formula drops the weight 1/‖𝒮‖; the correct bound has ‖𝒮‖²_{r,sup}. The lemma also omits k ≥ 0. Not certified in Lean: the claim lives on Riemann surfaces (formalizable PARTIALLY)."),
 "C26": ("REFUTED", True, 0.9, "critical", "Calculus/Proof error", None, "python",
         "The co-area identity ∫_{D(r)} k dV = ∫_0^r dt ∫_{C(t)} k dσ omits the factor 1/|∇|L|| = 1/‖𝒮‖_h that the paper's own Lemma 2.12 computation provides. Witness: ℂ, dz, metric 4|dz|², k = 1, r = 1: left 4π, right 2π (checks/C26_coarea.py)."),
 "C33": ("REFUTED", True, 0.9, "critical", "Counterexample", None, "python",
         "The lower bound T(r,ℛ) ≥ −Cr²/(4‖𝒮‖_{r,inf}) is false: on 𝔻 with 𝒮 = dz and h = 2λ/(1−|z|²)² (K = −1/λ, C = 1/λ), T(r,ℛ) = log((1−r²)/(1−r0²)) is independent of λ while the bound tends to 0 like λ^{−1/2}; at r0 = 0.1, r = 0.5, λ = 10⁴: T = −0.278 < −1.7·10⁻³ (checks/C33_scaled_poincare.py), for any normalisation of ‖𝒮‖. Same co-area omission as C26 (l. 568); the correct bound is −Cr²/(4‖𝒮‖²_{r,inf}). This changes the growth term in Theorem 3.7/4.2 and the hypothesis of Theorem III/Corollary 3.8 (‖𝒮‖_{r,inf}^{−1} should be ‖𝒮‖_{r,inf}^{−2}), although the adversary found those theorems salvageable by another route."),
 "C42": ("ASSUMPTION_GAP", True, 0.8, "critical", "Missing hypothesis", "∫_ℛ ω = 1 (normalised positive (1,1)-form)", "python",
         "Theorem II allows any positive (1,1)-form ω; T_{f,ω} scales linearly in ω while N̄ does not. f = e^z on ℂ, ℛ = ℙ¹, ω = 2ω_FS, a = 0, ∞, 1: (q−2)T_{f,ω} − ΣN̄ ≈ r/π (gap 3181.7 at r = 10⁴ vs log T = 8.8; checks/C43_unnormalized_omega.py). The proof's Chern identity (14) forces ∫ω = 1, never stated."),
 "C43": ("ASSUMPTION_GAP", True, 0.8, "critical", "Missing hypothesis", "∫_ℛ ω = 1 (normalised positive (1,1)-form)", "python",
         "Same as C42 (Theorem 4.1 is Theorem II). The proof additionally has the Gauss–Bonnet step in the wrong direction (C46, C47)."),
 "C37": ("ASSUMPTION_GAP", True, 0.75, "minor", "Missing hypothesis", "T_{f,ω}(r) → ∞ as r → R^𝒮", "python",
         "0 ≤ δ̄_f(a) fails without T → ∞: f(z) = z on 𝔻, a = 0, r0 = 1/2 gives δ̄_f(0) = −1.95 (checks/C37_disc_identity.py). The hypotheses of Theorem III force T → ∞, so the main results are unaffected."),
 "C49": ("REVIEWED_OK", False, 0.75, None, None, None, None,
         "Lean statement v1 rejected by the statement audit (ε-packaging of the O-term assumed the derivation's content); retargeted to informal. Adversary b6: the abstract limsup step is sound given F non-trivial, T > 0 and bounded ratios."),
}

def channels(cid, basis):
    ch = ["adversary"]
    if cid in LEAN:
        ch.insert(0, "lean")
    if basis == "python" or adv.get(cid, {}).get("checks"):
        ch.append("python")
    return ch

out = []
for cid, c in claims.items():
    a = adv.get(cid, {})
    v = {"claim_id": cid, "informal_review": a, "deviations": deviations.get(cid, []),
         "checks": a.get("checks", []), "missing_hypothesis": None, "refutation_basis": None}
    ls = LEAN.get(cid)
    if cid in DEC:
        st, err, conf, sev, cat, mh, basis, why = DEC[cid]
        if st == "REFUTED" and basis == "lean" and ls != "REFUTED":
            basis = "python"
            why += " Lean refutation not obtained; verdict rests on the verified counterexample (Python check + adversary)."
        elif st == "REFUTED" and basis == "lean":
            why += " Lean: `¬ claim` compiles on the audited (FAITHFUL) statement."
        v.update(audit_status=st, error_detected=err, confidence=conf, severity=sev, category=cat,
                 missing_hypothesis=mh, refutation_basis=basis if err else None, reasoning=why,
                 exact_quote=a.get("exact_quote") if err else None,
                 evidence=a.get("evidence", ""))
    elif ls == "PASSED":
        v.update(audit_status="PROVED", error_detected=False, confidence=0.95, severity=None, category=None,
                 exact_quote=None, evidence=a.get("evidence", ""),
                 reasoning="Lean proof of the frozen statement compiles with standard axioms; independent statement audit FAITHFUL(_WITH_DEVIATIONS). Adversary: " + str(a.get("outcome")))
    elif a.get("error_detected") and (a.get("confidence") or 0) >= 0.7:
        v.update(audit_status="REVIEWED_ERROR", error_detected=True, confidence=min(a["confidence"], 0.85),
                 severity=a.get("severity") or "minor", category=a.get("category"),
                 exact_quote=a.get("exact_quote"), evidence=a.get("evidence", ""),
                 missing_hypothesis=a.get("missing_hypothesis"),
                 refutation_basis="informal",
                 reasoning="Adversarial review found a specific defect: " + str(a.get("defect_location") or "") )
    elif a and not a.get("error_detected"):
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=min(a.get("confidence") or 0.6, 0.85),
                 severity=None, category=None, exact_quote=None, evidence=a.get("evidence", ""),
                 reasoning=("Lean attempt did not settle the statement (" + ls + "). " if ls else "") +
                           "Adversarial review completed its passes and found no defect.")
    else:
        v.update(audit_status="UNSETTLED", error_detected=False, confidence=0.0, severity=None, category=None,
                 exact_quote=None, evidence="", reasoning="No conclusive evidence.")
    deps_ref = [d for d in c.get("depends_on", []) if d in DEC and DEC[d][0] == "REFUTED"]
    if deps_ref:
        v["reasoning"] += " Rests on " + ", ".join(deps_ref) + " (refuted)."
    v["channels"] = channels(cid, v.get("refutation_basis"))
    out.append(v)

summary = (
 "53 claims extracted (12 targeted to Lean, 11 audited faithful and attempted, C49 retargeted to informal after its statement audit). "
 "Every claim got an adversarial review with Python counterexample search. Main findings: (1) the univalence claim at l. 206 is false "
 "(L = z²−z on ℂ∖{1/2,1}), and Definitions 2.3–2.6 do not make D^𝒮(r) relatively compact, so Lemma 2.11 and the closed-curve/simple-"
 "connectivity claims fail on admissible surfaces (missing hypothesis: L biholomorphic onto a disc); (2) the co-area formula in the proofs "
 "of Lemma 3.6 and of the T(r,ℛ) lower bound omits the weight 1/‖𝒮‖, making Lemma 3.6 and the bound −Cr²/(4‖𝒮‖_{r,inf}) false as stated "
 "(explicit counterexamples; correct power is 2); Theorem 3.4 survives since O(·) absorbs the factor 2, but the growth term of Theorems 3.7/4.2/III "
 "should carry ‖𝒮‖_{r,inf}^{-2}; (3) Theorems II/4.1 need ∫ω = 1, and the Gauss–Bonnet step of their proof argues the wrong inequality "
 "direction; (4) minor: inward/outward normal mislabel, Dynkin formula proof misapplies Itô to singular u, Φ in (9) is not integrable at antipodes, "
 "δ̄ ≥ 0 needs T → ∞. Lean settled the coefficient identities and calculus steps (see PROVED claims); Lean and the adversary did not disagree.")
res = {"verdicts": out, "verdict": "CRITICAL_ERRORS", "verdict_confidence": 0.82, "summary": summary}
json.dump(res, open(AUD / "verdicts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(Counter(v["audit_status"] for v in out))
