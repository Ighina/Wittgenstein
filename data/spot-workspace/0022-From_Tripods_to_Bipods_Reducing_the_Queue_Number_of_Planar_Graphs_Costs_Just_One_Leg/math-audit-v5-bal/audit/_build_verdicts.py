"""Assemble verdicts.json from adversary reviews, statement audits, Lean results and checks."""
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
claims = json.load(open(os.path.join(HERE, "claims.json"), encoding="utf-8"))["claims"]
reviews = {}
for f in glob.glob(os.path.join(HERE, "adversary_*.json")):
    for r in json.load(open(f, encoding="utf-8"))["reviews"]:
        reviews[r["claim_id"]] = r
audits = {}
for f in glob.glob(os.path.join(HERE, "statement_audit_*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for a in d.get("audits", d.get("claims", [])):
        audits[a["claim_id"]] = a

LEAN_PASSED = {"C04", "C10", "C14", "C20", "C28", "C34"}
PYTHON_OK = {"C26": "checks/C26_C31_counts.py", "C31": "checks/C26_C31_counts.py"}

# Informal findings adopted (claim -> (confidence, category override or None, extra reasoning))
ERRORS = {
    "C05": (0.78, None, "Orientation mismatch: Definition 3.2 / Lemma 3.3 put the joining edge at the shallow ends and keep deep suffixes, while the bags of Theorem 3.4 are joined at the deep end (v1,v2); Lemma 3.3 as stated can return a sub-bipod adjacent to neither p1 nor p2 (witness in checks/C05_orientation.py). Repairable by a mirrored prefix-keeping lemma."),
    "C06": (0.72, None, "Same orientation mismatch, triangular case: the new bag is called a bipod although its joining edge is at the deep ends, so Definition 3.2 P2b as written is not satisfied (checks/C08_lemma33_orientation.py)."),
    "C08": (0.75, None, "Same orientation mismatch, quadrangular case (l. 208); in addition e2 is defined with v2 in B_{x3} and e4 is a verbatim copy of e2 (both should refer to B_{x2} / B_{x4})."),
    "C15": (0.72, None, "Off-by-one in the proof of Lemma 3.7: layers L_0..L_d need d+1 path vertices but P = (p_1..p_d) has d, while l. 257 uses p_i for i in {0..d}. The lemma itself holds (C14, Lean PASSED)."),
    "C21": (0.75, None, "Claim 4.5 as stated (strict v_i(f) ≺_C v_i(f')) is false for two faces sharing the edge (v_1, v_2) — concrete Lemma 4.1 drawing in checks/C21_strict_order.py; the proof itself treats v_1(f) = v_1(f'). The non-strict version holds and suffices for Claim 4.7."),
    "C30": (0.72, None, "Case 'x = x′ but y ≠ y′' of Claim 4.12 (l. 426) does not follow: B_x ∩ L_i can contain both u^x_i and v^x_i, whose edges to two bags can nest (checks/C30_letter_rules.py). The assignment rule is in an image, so this is a proof gap, not a refutation of the 36-queue count."),
    "C33": (0.75, None, "Lemma 5.1 read with simple graphs fails: K_{2,3} with r = c1 needs 3 new edges for a triangulation but only 2 intra-layer non-adjacent pairs exist; two faces force the same diagonal ab (checks/C33_simple_triangulation.py). Holds if parallel edges are allowed or faces are first subdivided."),
}


def quote_ok(q):
    paper = open(os.path.join(HERE, "..", "..", "paper.md"), encoding="utf-8").read()
    return q if q and q in paper else None


verdicts = []
for c in claims:
    cid = c["claim_id"]
    r = reviews.get(cid, {})
    a = audits.get(cid, {})
    v = {
        "claim_id": cid,
        "informal_review": r,
        "deviations": a.get("deviations", []) if a else [],
        "missing_hypothesis": None,
        "checks": list(r.get("checks", [])),
        "channels": ["adversary"],
    }
    if cid in LEAN_PASSED:
        v.update(audit_status="PROVED", error_detected=False, confidence=0.95, severity=None,
                 category=None, exact_quote=None, channels=["lean", "adversary"],
                 evidence="Lean proof of the frozen statement compiles (standard axioms); "
                          "independent statement audit: " + str(a.get("verdict")),
                 reasoning="Lean PASSED on an audited statement; adversary: "
                           + str(r.get("outcome")) + ".")
        if cid == "C28":
            v["reasoning"] += (" The order definition on l. 393 says 'i ≤ j' where i < j is meant "
                               "(otherwise v_i ≺ u_i contradicts u_i ≺ v_i); Lean uses the intended "
                               "lexicographic order.")
        if cid == "C14":
            v["reasoning"] += " The proof's path indexing off-by-one is reported on C15."
    elif cid in PYTHON_OK:
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=0.85, severity=None,
                 category=None, exact_quote=None, channels=["python", "adversary"],
                 evidence="Recomputed: 3·2·6+⌊6/2⌋ = 39; 2+36 = 38 queues, 12+1 = 13 intra-layer, 38−13 = 25.",
                 reasoning="Arithmetic recomputed in Python; agrees with the paper.")
        v["checks"].append(PYTHON_OK[cid])
    elif cid in ERRORS:
        conf, cat, why = ERRORS[cid]
        v.update(audit_status="REVIEWED_ERROR", error_detected=True, confidence=conf,
                 severity=r.get("severity") or "minor", category=cat or r.get("category"),
                 exact_quote=quote_ok(r.get("exact_quote")), evidence=r.get("evidence"),
                 reasoning=why, refutation_basis="python" if r.get("counterexample") else "informal")
        if cid in ("C21", "C33"):
            v["channels"] = ["adversary", "python"]
    else:
        conf = min(float(r.get("confidence") or 0.5), 0.85)
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=conf, severity=None,
                 category=None, exact_quote=None, evidence=r.get("evidence"),
                 reasoning="Adversarial informal review found no specific defect ("
                           + str(r.get("outcome")) + "). Not formalised: "
                           + c.get("formalizability_note", ""))
    deps = [d for d in c.get("depends_on", []) if d in ERRORS]
    if deps:
        v["reasoning"] += " Rests on " + ", ".join(deps) + " (proof defects reported there; repairable)."
    verdicts.append(v)

out = {
    "verdicts": verdicts,
    "verdict": "MINOR_ERRORS",
    "verdict_confidence": 0.7,
    "summary": (
        "37 claims inventoried from a partly garbled OCR text (several statements, including "
        "Definition 1.1's base cases, Theorem 3.4, Lemma 4.1, Claims 4.4/4.11 and the Theorem 4.9 "
        "queue rules, survive only as images). Six crisp claims were formalised, independently "
        "audited and proved in Lean: Lemma 3.7 (C14), Claim 4.4's no-nesting argument (C20), "
        "Claim 4.10 (C28) and three proof steps (C04, C10, C34). Arithmetic (39, 38, 13, 25) was "
        "recomputed. The main planar results (Thms 1.2-1.7) cannot be formalised (no planar "
        "embeddings in Mathlib) and were reviewed adversarially only. Findings, all minor and "
        "repairable: a bipod orientation mismatch between Definition 3.2/Lemma 3.3 and their use "
        "in Theorem 3.4 (C05, C06, C08, plus e2/e4 typos); an off-by-one in the path of Lemma 3.7's "
        "proof (C15); Claim 4.5 false as stated with strict order (C21); a non-following case in "
        "Claim 4.12 (C30); Lemma 5.1 false for simple graphs (C33, K_{2,3}). No main bound was "
        "shown false. Lean and the adversary did not disagree on any claim."
    ),
}
json.dump(out, open(os.path.join(HERE, "verdicts.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(len(verdicts), "verdicts;", sum(v["error_detected"] for v in verdicts), "errors")
