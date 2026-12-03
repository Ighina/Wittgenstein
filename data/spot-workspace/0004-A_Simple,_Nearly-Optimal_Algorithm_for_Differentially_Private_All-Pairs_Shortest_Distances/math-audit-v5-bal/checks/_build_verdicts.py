import glob
import json
from pathlib import Path

AUD = Path(__file__).resolve().parent.parent / "audit"
claims = {c["claim_id"]: c for c in json.loads((AUD / "claims.json").read_text(encoding="utf-8"))["claims"]}
adv = {}
for f in sorted(glob.glob(str(AUD / "adversary_*.json"))):
    for r in json.loads(Path(f).read_text(encoding="utf-8"))["reviews"]:
        adv[r["claim_id"]] = r
audits = {}
for f in sorted(glob.glob(str(AUD / "statement_audit_*.json"))):
    d = json.loads(Path(f).read_text(encoding="utf-8"))
    for r in (d.get("audits") or d.get("verdicts") or []):
        audits[r["claim_id"]] = r  # later batches override (C14, C35 v2)

LEAN_PASSED = {"C07", "C08", "C12", "C14", "C19", "C32", "C34", "C36", "C38", "C40", "C41"}
LEAN_REFUTED = {"C06": "minor", "C29": "minor", "C37": "critical", "C51": "minor"}

# (status, error, confidence, severity, basis, extra reasoning)
INFORMAL = {
    "C09": ("REFUTED", True, 0.88, "critical", "python",
            "Python simulation (checks/C09_tHop_input_perturbation.py): on K_n with zero weights the noisy t-hop distance is the minimum over many paths, error Θ(t log n/ε); ratio to the claimed O(√t log(n/γ)/ε) grows with t (1.27, 3.27, 6.76, 9.63 at t = 4, 16, 64, 128). Not formalisable in Lean (probabilistic algorithm guarantee). Root cause: proof step C11."),
    "C11": ("REVIEWED_ERROR", True, 0.85, "critical", "informal",
            "Lemma 2.4 is applied to a data-dependent path: the noisy minimiser is chosen by the noise, so the error is not a fixed sum of ≤ t Laplace variables."),
    "C15": ("REVIEWED_ERROR", True, 0.72, "minor", "informal",
            "Recursion depth exceeds log n when the root part T₀ has ⌈n/2⌉ vertices; a 3-vertex path loses 1.26ε. Repairable with Lap(⌈log₂ n⌉/ε)."),
    "C18": ("REVIEWED_ERROR", True, 0.80, "critical", "informal",
            "Privacy (l. 144): Lemma 3.2 is for a public tree but the shortest-path trees depend on the private weights (see C50); accuracy bound (2) rests on the refuted Lemma 3.1 (C09)."),
    "C21": ("REFUTED", True, 0.85, "critical", "python",
            "Python simulation on a layered complete-bipartite-between-layers graph (checks/C21_lemma31_layered.py): error/(√t log(n/γ)) grows ~0.59√t. Random witness, not a concrete instance, so no Lean certification. Inherits from C09/C11; counted once with C09 in the findings narrative."),
    "C24": ("REVIEWED_ERROR", True, 0.75, "critical", "informal",
            "Same data-dependent-tree privacy gap as C18/C50 under advanced composition, and reuses bound (2) from the refuted Lemma 3.1."),
    "C28": ("REVIEWED_ERROR", True, 0.80, "minor", "informal",
            "At k = 1 (allowed: k ∈ ℤ⁺) the additive term has factor log k = 0; no ε-DP algorithm has zero additive error (checks/C28_k1_impossibility.py). The log-simplification step is Lean-refuted at k = 1 (C29)."),
    "C30": ("REVIEWED_ERROR", True, 0.78, "minor", "informal",
            "Same k = 1 defect as Theorem 4.1 (C28, C29 Lean-refuted)."),
    "C31": ("REVIEWED_ERROR", True, 0.85, "minor", "informal",
            "Introduction (l. 41, 51) states O(√(k n^{1/(2k)})) = √k n^{1/(4k)}, inconsistent with the abstract and Theorems 4.2/4.4 (√k n^{1/(2k)}); ratio n^{1/(4k)} unbounded (checks/C31_intro_exponent.py)."),
    "C35": ("REFUTED", True, 0.93, "critical", "python",
            "Deterministic counterexample (checks/C37_C35_counterexample.py): n = 4096, k = 3, i = 1 is in range, t = 13309 and (t/4)·n^{1/3} = 53236 > n ≥ |A₁|, so the event has probability 0. With k = ⌊log₂ n⌋, i = 1 it fails for every n in [8, 200000]. Lean certification of the lemma itself failed the statement audit twice (necessary-condition encoding judged a weakened conclusion); the defective step |A^r_i|·t ≤ n is Lean-REFUTED as C37."),
    "C39": ("REFUTED", True, 0.88, "critical", "python",
            "Exact computation (checks/C39_lemma45_exact.py, cross-checked by Monte Carlo C39_lemma45_mc.py): unit-weight path, n = 2^15, k = 3, i = 1: failure probability 2.79e-7 (ln) / 7.82e-8 (log₂) ≫ 1/n² = 9.3e-10. Rests on Lemma 4.4 (C35, refuted) and the invalid independence step (C52). Not formalisable (probabilistic)."),
    "C42": ("REVIEWED_ERROR", True, 0.72, "minor", "informal",
            "The ceiling in t is dropped: t·k exceeds (100/log 2) n^{1/k} log² n, e.g. n = 8, k = 3 (1248 > 1247.66), and at every n = 2^j with k = j. Lean certification not attempted: under the 'for all n sufficiently large' reading a refutation for all large n needs irrationality of 200 j log 2. Harmless (+k repairs it)."),
    "C43": ("REVIEWED_ERROR", True, 0.70, "minor", "informal",
            "There are t(k−1) trees (i ∈ [k−1]), not t·k = 100 k n^{1/k} log n; harmless upper bound, and the printed equality drops the ceiling."),
    "C46": ("REVIEWED_ERROR", True, 0.80, "critical", "informal",
            "The proof establishes at best log^{3.5} n where the theorem claims log^{2.5} n · log k (display (3) drops the log n in t; Lean-REFUTED as C51), and the stretch/membership step rests on Lemma 4.5 (C39, refuted; C47). The 1/n² success term has no valid proof."),
    "C47": ("REVIEWED_ERROR", True, 0.80, "critical", "informal",
            "Uses Lemma 4.5 simultaneously for all u, i, r; at the C39 witness ≈300 violations are expected, so the event fails w.p. ≈1. The hypothesis 'w closest to u in A^r_i' is not established and indices i/l are mixed."),
    "C48": ("REVIEWED_ERROR", True, 0.78, "critical", "informal",
            "Printed per-tree privacy ε/(2√2(t·k) log(2/δ)) lacks the square root; even with it, √(t k) carries an extra √log n (≈ log^3 n vs claimed log^{2.5} n · log k); stretch inherits C39; cites a nonexistent 'Theorem E.2'."),
    "C50": ("REVIEWED_ERROR", True, 0.80, "critical", "informal",
            "Lemma 3.2 is private only for a fixed tree; the shortest-path trees T_z depend on private weights. A triangle with near-tied weights flips T_z between path and star across neighbouring inputs; density ratio of the tree mechanism's outputs is unbounded (checks/C50_tree_dependent_dp.py). 'Trees are not released' does not repair basic composition. Affects Theorems 3.1, 3.2 (and analogously Section 4)."),
    "C52": ("REFUTED", True, 0.85, "critical", "python",
            "Simulation of the paper's own sampling (checks/C52_tz_sampling_sim.py), k = 3, n = 1e6: per-vertex probability that some r fails ≈ 0.05 versus the claimed ≤ 1e-12; per-r failure ≈ 4e-7 vs the product bound ≈ 1e-280. The events share A^r_i − {w} and are positively correlated, so the product is not an upper bound."),
}

V = []
for cid, c in claims.items():
    a = adv.get(cid, {})
    au = audits.get(cid, {})
    dev = au.get("deviations") or []
    v = {"claim_id": cid, "informal_review": a, "deviations": dev, "checks": a.get("checks") or [],
         "missing_hypothesis": None, "exact_quote": None, "severity": None, "category": a.get("category")}
    if cid in LEAN_PASSED:
        v.update(audit_status="PROVED", error_detected=False, confidence=0.95, channels=["lean", "adversary"],
                 evidence="Lean proof of the frozen statement compiles (standard axioms); statement audit faithful.",
                 reasoning=f"Lean PASSED on an audited statement ({au.get('verdict')}). Adversary: {a.get('outcome')}.")
        if cid == "C41":
            v["reasoning"] += " The numeric last step is proved; the earlier independence step of the same display is reported separately as C52 (refuted)."
        if cid == "C14":
            v["reasoning"] += " Abstracted to the size recursion (partial formalisation, declared)."
    elif cid in LEAN_REFUTED:
        sev = LEAN_REFUTED[cid]
        v.update(audit_status="REFUTED", error_detected=True, confidence=0.95 if sev == "critical" else 0.93,
                 severity=sev, channels=["lean", "adversary", "python"], refutation_basis="lean",
                 exact_quote=a.get("exact_quote") or c.get("key_quote"),
                 evidence=a.get("evidence") or "",
                 reasoning=f"Lean proof of ¬claim compiles on a statement the independent audit found {au.get('verdict')}; witness: {(a.get('counterexample') or '')}")
        if cid == "C06":
            v["missing_hypothesis"] = "n ≥ 1 (log n ≥ 0); every use in the paper has n ≥ 2, so downstream results are unaffected."
            v["reasoning"] += " Witness x = 1/2, n = 1/2, m = 1 lies in the stated domain n > 0."
        if cid == "C29":
            v["missing_hypothesis"] = "k ≥ 2 (or log(k+1) in place of log k)."
        if cid == "C51":
            v["reasoning"] += " Polylog-factor error: Theorem 4.3's proof yields log^{3.5} n rather than log^{2.5} n · log k; Õ-level claims unaffected."
    elif cid in INFORMAL:
        st, err, conf, sev, basis, why = INFORMAL[cid]
        v.update(audit_status=st, error_detected=err, confidence=conf, severity=sev,
                 channels=["adversary", "python"] if basis == "python" else ["adversary"],
                 refutation_basis=basis, exact_quote=a.get("exact_quote") or c.get("key_quote"),
                 evidence=a.get("evidence") or "", reasoning=why)
    else:
        conf = min(float(a.get("confidence") or 0.7), 0.85)
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=conf, channels=["adversary"],
                 evidence=a.get("evidence") or "",
                 reasoning=f"Adversarial review completed its passes and found no defect ({a.get('outcome')}).")
        if c["verification_target"] == "citation":
            v["reasoning"] += " Cited result; checked for hypothesis match against its use, not against the source."
    deps = [d for d in c.get("depends_on", []) if d in LEAN_REFUTED or (d in INFORMAL and INFORMAL[d][1])]
    if deps:
        v["reasoning"] += " Rests on " + ", ".join(deps) + " (found defective)."
    V.append(v)

out = {
    "verdicts": V,
    "verdict": "CRITICAL_ERRORS",
    "verdict_confidence": 0.90,
    "summary": (
        "52 claims. Lean settled 15 audited statements: 11 PROVED (Prop. E.2, log simplifications, hitting-set bound, "
        "cluster disjointness, Lemma 4.3 identity, Bernoulli/Chernoff/sum-integral/1−n^{-7} numeric steps, hop-count recursion) "
        "and 4 REFUTED (Prop. E.1 for n<1; the log k simplification at k=1 behind Thms 4.1/4.2; the step |A^r_i|·t ≤ n behind "
        "Lemma 4.4; display (3) of Thm 4.3 dropping a log n factor). The adversarial review with Python found the paper's "
        "central Lemma 3.1 (√t error for t-hop input perturbation) false — the noisy shortest path is data-dependent and the "
        "error is Θ(t log n/ε) — which removes the accuracy basis of Theorems 3.1/3.2 (the n^{1/3} and n^{1/4} results); a "
        "privacy gap (Lemma 3.2 applied to weight-dependent shortest-path trees); Lemma 4.4 false for k in the stated range; "
        "Lemma 4.5 false (exact failure probability ≫ 1/n²) via an invalid independence step; hence Theorem 4.3/4.4 proofs "
        "do not hold as written. Minor: k = 1 in Thms 4.1/4.2, intro exponent inconsistency, dropped ceilings, tree count, "
        "centroid depth. Channels agree everywhere they overlap; Lemma 4.4's Lean encoding failed the statement audit twice, "
        "so it rests on a deterministic Python counterexample plus the Lean-refuted step C37."),
}
(AUD / "verdicts.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print(len(V), sum(1 for v in V if v["error_detected"]))
