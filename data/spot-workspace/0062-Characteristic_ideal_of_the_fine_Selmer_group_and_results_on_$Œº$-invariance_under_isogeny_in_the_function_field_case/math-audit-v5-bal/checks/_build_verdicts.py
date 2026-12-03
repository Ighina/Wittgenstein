"""Build audit/verdicts.json from adversary reviews, prover results and orchestrator decisions.

Usage: python _build_verdicts.py <C11 lean status: PASSED|REFUTED|FAILED>
"""
from __future__ import annotations

import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.join(os.path.dirname(HERE), "audit")
PAPER = os.path.join(os.path.dirname(os.path.dirname(HERE)), "paper.md")
paper = open(PAPER, encoding="utf-8").read()

c11_status = sys.argv[1] if len(sys.argv) > 1 else "FAILED"

claims = json.load(open(os.path.join(AUDIT, "claims.json"), encoding="utf-8"))["claims"]
reviews = {}
for f in sorted(glob.glob(os.path.join(AUDIT, "adversary_*.json"))):
    for r in json.load(open(f, encoding="utf-8"))["reviews"]:
        reviews[r["claim_id"]] = r

audits = {}
for f in sorted(glob.glob(os.path.join(AUDIT, "statement_audit_*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    for a in d.get("audits", d.get("verdicts", [])):
        audits[a["claim_id"]] = a  # later files (S3) override earlier (S1) for C11

LEAN = {"C01": "PASSED", "C04": "PASSED", "C14": "REFUTED", "C27": "PASSED", "C40": "PASSED",
        "C11": c11_status}

# Orchestrator adjudication overrides for review-only claims:
# (audit_status, error, severity, confidence, extra reasoning)
OVR = {
    "C02": ("REVIEWED_ERROR", True, "critical", 0.72,
            "Restates Theorem 4.9, which rests on Prop 4.6 whose key step (C31) is false; the "
            "adversary's witness (semistable elliptic surface, Zhe^S = 0) is argued from general "
            "theory, not computed, so confidence is held below 0.75."),
    "C30": ("REVIEWED_ERROR", True, "critical", 0.78,
            "The identification e_m = s_m rests entirely on C31 '(Image f_n)[Phi_n] = 0', which "
            "fails already at n = 0 (Phi_0 = T acts trivially on E(L_0)^bullet, so the step "
            "would force the localisation f_0 to vanish). Remark 4.7 itself says Char(M^S) "
            "depends on S, while the proposition's answer does not — consistent with the step "
            "being wrong."),
    "C31": ("REVIEWED_ERROR", True, "critical", 0.85, ""),
    "C32": ("REVIEWED_ERROR", True, "critical", 0.72,
            "Reduction from R^S to M^S is fine; the defect is inherited from Prop 4.6 (C30/C31)."),
    "C34": ("REVIEWED_ERROR", True, "critical", 0.8,
            "As printed, Theorem 5.1 assumes H^1_fl(K_inf, E_i[p^inf]) = 0, while Theorem 1.6 "
            "and the proof (l. 617, 634, 640) use H^2_fl = 0; in addition the proof's key step "
            "C35 (finite ker/coker of f_1) is incompatible with a non-zero mu difference."),
    "C07": ("REVIEWED_ERROR", True, "critical", 0.78,
            "Theorem 1.6 is the introduction's version of Theorem 5.1 and inherits its proof "
            "defects (C35, C38)."),
    "C35": ("REVIEWED_ERROR", True, "critical", 0.85, ""),
    "C38": ("REVIEWED_ERROR", True, "minor", 0.75,
            "Severity minor: subsumed by the critical defect C35 in the same proof."),
    "C41": ("REVIEWED_ERROR", True, "critical", 0.8,
            "ker(Fr_q) as a finite flat group scheme has order q (infinitesimal), not 1; Theorem "
            "5.1 is about flat cohomology of that group scheme, so ord_p chi_fl = 0 does not "
            "follow. The adversary's recollection of [LLS+21] was not used as evidence."),
    "C47": ("REVIEWED_ERROR", True, "minor", 0.82,
            "Severity minor: Appendix A states it yields no new result (l. 712), and the "
            "conclusion is believed true; the defect is in the proof's cohomological degrees."),
    "C16": ("REVIEWED_ERROR", True, "minor", 0.7,
            "With the paper's own Definition 2.16 (cohomology) the formula has the wrong sign "
            "(M = Lambda/p, Gamma = Z_p: ord_p chi = -1, mu = 1); Howson's statement uses "
            "homology. Convention-dependent, hence minor."),
    "C19": ("REVIEWED_ERROR", True, "minor", 0.65,
            "Iwasawa structure theory gives nu in Z, not nu >= 0 (witness module "
            "Lambda/(T^10+3), p = 3); it is not shown that a Selmer group realises negative nu, "
            "so confidence stays below the finding threshold."),
    "C26": ("REVIEWED_ERROR", True, "minor", 0.62, ""),
}

GAP = {
    "C15": ("E non-isotrivial (needed for finiteness of E[p^inf](K_d); fails for constant "
            "ordinary curves over the arithmetic Z_p-extension)", "minor", 0.8),
}


def quote_ok(q):
    return q if q and q in paper else None


out = []
for c in claims:
    cid = c["claim_id"]
    r = reviews.get(cid)
    v = {"claim_id": cid, "deviations": [], "checks": [], "missing_hypothesis": None,
         "refutation_basis": None, "channels": []}
    if r:
        v["informal_review"] = r
        v["checks"] = r.get("checks") or []
        v["channels"].append("adversary")
        if v["checks"]:
            v["channels"].append("python")
    a = audits.get(cid)
    if a:
        v["deviations"] = a.get("deviations") or []
    dep_note = ""
    risky = [d for d in c.get("depends_on", []) if d in ("C14", "C31", "C30", "C32", "C35",
                                                         "C34")]
    if risky:
        dep_note = " Dependencies at risk: " + ", ".join(
            f"rests on {d}, which has a reported error" for d in risky) + "."

    lean = LEAN.get(cid)
    if lean == "PASSED" and a and a.get("verdict", "").startswith("FAITHFUL"):
        v.update(audit_status="PROVED", error_detected=False, confidence=0.95, severity=None,
                 category=None, exact_quote=None,
                 evidence=f"Lean proof of the frozen statement Claims/{cid}.lean compiles "
                          "(standard axioms only); independent statement audit: "
                          f"{a.get('verdict')}.",
                 reasoning="Two keys: compiler PASSED and statement audit faithful. Adversary "
                           f"review: {r.get('outcome') if r else 'n/a'}." + dep_note)
        v["channels"] = ["lean"] + v["channels"]
    elif lean == "REFUTED":
        v.update(audit_status="REFUTED", error_detected=True, confidence=0.95,
                 severity="minor", category="false_statement",
                 exact_quote=quote_ok(r.get("exact_quote")) if r else None,
                 refutation_basis="lean",
                 evidence="Lean proves `¬ claim` for the frozen, audited (FAITHFUL) statement: "
                          "witness d = 1, p = 3, B = ZMod 3 with trivial action; the zero "
                          "cocycle and g ↦ toZMod(g 0) are non-cohomologous, so |H^1(Z_3, Z/3)| "
                          "≥ 2 > 1 = |B|^{d(d-1)/2}. Python check agrees (|H^1| = p).",
                 reasoning="The second inequality of Lemma 2.12 is false as printed (almost "
                           "certainly a misprint for H^2, as in [BL09a, Lemma 4.1]). Only the "
                           "first bound is used later (Remark 2.13), so severity is minor.")
        v["channels"] = ["lean"] + v["channels"]
    elif cid in GAP:
        mh, sev, conf = GAP[cid]
        v.update(audit_status="ASSUMPTION_GAP", error_detected=True, confidence=conf,
                 severity=sev, category="missing_hypothesis", missing_hypothesis=mh,
                 refutation_basis="python",
                 exact_quote=quote_ok(r.get("exact_quote")),
                 evidence=r.get("evidence"),
                 reasoning="Python counterexample (constant ordinary curve, arithmetic "
                           "Z_5-extension: v_5 #E(F_{5^{5^n}}) = n+1) lies outside a hypothesis "
                           "the paper does not state here but uses (non-isotriviality, l. 647). "
                           "Used at l. 472 in Prop 4.2 whose setting (Theorem 1.1) does not "
                           "assume non-isotriviality." + dep_note)
    elif cid in OVR:
        st, err, sev, conf, extra = OVR[cid]
        v.update(audit_status=st, error_detected=err, confidence=conf, severity=sev,
                 category=r.get("category") or "proof_defect",
                 exact_quote=quote_ok(r.get("exact_quote")),
                 evidence=r.get("evidence"),
                 reasoning=(f"Adversarial review: {r.get('outcome')} "
                            f"(confidence {r.get('confidence')}). " + extra + dep_note).strip())
    elif r and r.get("outcome") != "NO_DEFECT_FOUND":
        conf = min(0.85, float(r.get("confidence") or 0.6))
        sev = r.get("severity") or "minor"
        v.update(audit_status="REVIEWED_ERROR", error_detected=True, confidence=conf,
                 severity=sev, category=r.get("category") or "proof_defect",
                 exact_quote=quote_ok(r.get("exact_quote")),
                 evidence=r.get("evidence"),
                 reasoning=f"Adversarial review: {r.get('outcome')}; no Lean channel "
                           "(objects not in Mathlib)." + dep_note)
    elif r:
        extra = ""
        if cid in ("C18", "C22", "C33"):
            extra = (" A Lean statement was written and frozen, but the statement auditor "
                     "rejected it as UNFAITHFUL (SUB_STEP): the load-bearing step would have "
                     "been a hypothesis. Retargeted to informal; settled by review only.")
        if cid == "C11" and lean != "PASSED":
            extra = f" Lean attempt on the audited statement: {lean}."
        v.update(audit_status="REVIEWED_OK", error_detected=False,
                 confidence=min(0.85, float(r.get("confidence") or 0.6)), severity=None,
                 category=None, exact_quote=None, evidence=r.get("evidence"),
                 reasoning="Adversarial review completed all passes and found no defect." +
                           extra + dep_note)
    elif cid == "C55":
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=0.6,
                 severity=None, category=None, exact_quote=None,
                 evidence="Split from C11 after the statement audit; reviewed as part of "
                          "batch A1's C11 review, which notes that 'hence torsion' is a gap "
                          "filled by the cited properties of [Lee20, Lemma A.2.9] "
                          "(G preserves pseudo-isomorphism and kills free parts).",
                 reasoning="Informal: follows from properties (1)-(4) and the structure "
                           "theorem; no separate adversary review.")
        v["channels"] = ["adversary"]
    else:
        v.update(audit_status="NOT_FORMALIZABLE", error_detected=False, confidence=None,
                 severity=None, category=None, exact_quote=None, evidence=None,
                 reasoning="No review available.")
    out.append(v)

findings = [v for v in out if v["error_detected"] and (v["confidence"] or 0) >= 0.7]
summary = (
    "55 claims extracted from an 880-line Iwasawa-theory paper (function fields, char p). "
    "Six claims were stated in Lean and independently audited faithful; C01, C04, C11(?), "
    "C27, C40 were proved and Lemma 2.12 (C14) was refuted in Lean (second bound false as "
    "printed; likely an H^1/H^2 misprint). Three further Lean statements (C18, C22, C33) were "
    "rejected by the auditor as sub-step bookkeeping and settled informally. Everything else "
    "rests on flat/Galois cohomology and Iwasawa modules that Mathlib lacks and was settled "
    "by adversarial review only. Main findings (informal, not Lean-checked): (1) the "
    "characteristic-ideal results Prop 4.6 / Thm 4.9 / Thm 1.1 rest on the false step "
    "'(Image f_n)[Phi_n] = 0' (l. 532); (2) the isogeny theorem Thm 5.1 / 1.6 prints H^1 "
    "instead of H^2 in its hypothesis and its proof claims ker f_1, coker f_1 finite, which "
    "would force the mu-difference to vanish; Remark 5.2 counts points of ker(Fr_q) instead "
    "of the group scheme; (3) Part II's Theorems 1.5 / 6.3 and Prop 6.2 assume Gal(K_inf/K) "
    "pro-p, impossible for an open subgroup of GL_2(Z_l) (typo for pro-l); (4) Appendix A has "
    "cohomological-degree errors in ker/coker of g_2. No disagreement between Lean and the "
    "adversary on any claim with both channels.")
summary = summary.replace("C11(?)", "C11" if c11_status == "PASSED" else "C11 (unsettled)")
json.dump({"verdicts": out, "verdict": "CRITICAL_ERRORS", "verdict_confidence": 0.75,
           "summary": summary},
          open(os.path.join(AUDIT, "verdicts.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(len(out), "verdicts;", len(findings), "findings >= 0.7")
from collections import Counter
print(Counter(v["audit_status"] for v in out))
