"""Write audit/verdicts.json from the adversary reviews, statement audits and Lean results.

LEAN maps claim id -> confirmed `verify` status (PASSED / REFUTED / FAILED / None).
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
LEAN = json.loads(sys.argv[1])

reviews = {}
for b in "ABC":
    for r in json.loads((HERE / f"adversary_{b}.json").read_text(encoding="utf-8"))["reviews"]:
        reviews[r["claim_id"]] = r
audits = {}
for f in ["statement_audit_S1.json", "statement_audit_S2.json", "statement_audit_S1b.json"]:
    d = json.loads((HERE / f).read_text(encoding="utf-8"))
    for a in d.get("audits", d.get("verdicts", [])):
        audits[a["claim_id"]] = a  # S1b (C05 v2) overrides S1
claims = json.loads((HERE / "claims.json").read_text(encoding="utf-8"))["claims"]

DEPS = {c["claim_id"]: c["depends_on"] for c in claims}

C15_EVIDENCE = (
    "Lemma 3.2 (proved in Lean, C14) bounds only the insertions $\\sum_j |\\tilde S_j \\setminus S_{j-1}|$. "
    "The running time also needs the cost of the merge $S_j = \\tilde S_j \\cup S_{j-1}$, which l. 52 delegates "
    "to Fischer–Wennmann's bit-wise OR. That OR is charged per position where the two strings differ, and "
    "Fischer–Wennmann bound the differences by the insertions through $|S\\setminus(S+p)| = |(S+p)\\setminus S|$. "
    "After trimming, $|\\tilde S_j| = |L_{j-1}|$, and the differing positions number $2\\cdot\\text{ins}_j + |R_{j-1}|$, "
    "which insertions do not bound. Witness (checks/C15_merge_cost.py, re-run by the orchestrator): "
    "with $D=1024$ there are 1129 jobs and 642 insertions ($\\le d_{\\max}+1$, as Lemma 3.2 says), but 271773 differing "
    "positions even inside the window $[p_j..d_j]$. That is $\\Theta(n\\cdot d_{\\max})$ merge work, against the claimed "
    "$\\tilde O(n+d_{\\max})$. The theorem itself (an open question of [5]) is not refuted; its proof does not establish it."
)


def v(cid, status, err, conf, **kw):
    r = reviews.get(cid)
    out = {
        "claim_id": cid, "audit_status": status, "error_detected": err, "confidence": conf,
        "severity": kw.get("severity"), "category": kw.get("category"),
        "exact_quote": kw.get("exact_quote"), "evidence": kw.get("evidence", ""),
        "reasoning": kw.get("reasoning", ""), "channels": kw.get("channels", ["adversary"]),
        "refutation_basis": kw.get("refutation_basis"), "missing_hypothesis": None,
        "deviations": kw.get("deviations", []), "checks": kw.get("checks", []),
        "informal_review": r,
    }
    return out


verdicts = []
for c in claims:
    cid = c["claim_id"]
    r = reviews[cid]
    a = audits.get(cid)
    devs = (a or {}).get("deviations", []) if a else []
    lean = LEAN.get(cid)
    if cid == "C15":
        verdicts.append(v(cid, "REVIEWED_ERROR", True, 0.75, severity="critical",
                          category="Invalid inference / unsupported complexity bound",
                          exact_quote=c["key_quote"], evidence=C15_EVIDENCE,
                          reasoning="Adversary (batch B) found the gap and gave a counterexample family. Adversaries A and C "
                                    "found the same gap independently (C14 note, C20). The orchestrator re-ran the script. "
                                    "Lean proved the insertion bound (C14), so the gap is in the step from insertions to running time.",
                          channels=["adversary", "python", "lean"], checks=["checks/C15_merge_cost.py",
                                                                             "checks/C14_merge_cost_vs_insertions.py"]))
        continue
    if cid == "C20":
        verdicts.append(v(cid, "REVIEWED_ERROR", True, 0.7, severity="critical",
                          category="Invalid inference / unsupported complexity bound",
                          exact_quote=r.get("exact_quote") or c["key_quote"],
                          evidence=r.get("evidence", ""),
                          reasoning="Same merge-cost gap as C15. Lemma 4.1 is proved in Lean (C19) but bounds only insertions. "
                                    "For m ≥ 2 the per-job split/shift is also not O(1) string operations. Rests on C19 "
                                    "(proved) and on the C15 accounting (defective).",
                          channels=["adversary", "python"], checks=["checks/C20_merge_mismatches.py"]))
        continue
    if cid == "C11":
        verdicts.append(v(cid, "REVIEWED_ERROR", True, 0.7, severity="minor",
                          category=r.get("category"), exact_quote=r.get("exact_quote") or c["key_quote"],
                          evidence=r.get("evidence", ""),
                          reasoning="Adversary B: under the split convention of l. 44, the string operations at l. 52 are off by "
                                    "one, or the trim is out of range. The cases p_j > d_j and p_j = 0 are undefined. These are "
                                    "locally fixable implementation slips.",
                          channels=["adversary", "python"], checks=["checks/C11_string_ops.py"]))
        continue
    if lean in ("PASSED", "REFUTED"):
        status = "PROVED" if lean == "PASSED" else "REFUTED"
        verdicts.append(v(cid, status, lean == "REFUTED", 0.95,
                          reasoning=f"Lean {lean} on the frozen statement (audit: {a.get('verdict') if a else None}). "
                                    f"The adversary found no defect (confidence {r.get('confidence')}).",
                          channels=["lean", "adversary"], deviations=devs))
        continue
    if c["verification_target"] == "lean":
        # formalised, Lean did not settle it -> informal review stands
        verdicts.append(v(cid, "REVIEWED_OK", False, min(0.85, r.get("confidence") or 0.6),
                          reasoning=f"Lean status {lean}; not settled. The adversary found no defect (brute-force checks).",
                          deviations=devs))
        continue
    reason = "Adversarial review found no defect."
    if c["verification_target"] == "citation":
        reason += " Citation claim: checked for plausibility and hypothesis match only, not against the sources."
    if cid in ("C16", "C22"):
        reason += " Note: the time bound rests on C15, whose merge-cost accounting is defective."
    verdicts.append(v(cid, "REVIEWED_OK", False, min(0.85, r.get("confidence") or 0.6), reasoning=reason))

out = {
    "verdicts": verdicts,
    "verdict": "CRITICAL_ERRORS",
    "verdict_confidence": 0.72,
    "summary": (
        "23 claims. Lean, with an independent statement audit, proved the combinatorial core: Lawler–Moore DP correctness "
        "(C05, with EDF order), the invariant and split (C06, C07), equality of the refined update with the LM sets (C08), "
        "Lemma 3.2 and its two proof steps (C12–C14), and Lemma 4.1 and its step (C18, C19). Statuses of the Lean claims "
        "are as listed. The auditor caught one mistranslation of mine: C05 v1 omitted the sortedness and was false; "
        "fixed in v2. The main finding is not in any lemma. The O~(n + d_max) running time (C15, and C20 for m machines) "
        "does not follow from Lemma 3.2. That lemma counts insertions, but the OR-merge 'as in Fischer–Wennmann' costs "
        "the number of differing positions. With trimming, the count is 2·ins + |R_{j-1}|, which Python shows is "
        "Θ(n·d_max) on explicit families. Minor: string-index slips in the l. 52 implementation (C11). Typos: i/j in "
        "Lemma 3.2, S ⊆ [n] at l. 48, J vs J* at l. 19. Citations were not checked against sources."
    ),
}
(HERE / "verdicts.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(verdicts))
