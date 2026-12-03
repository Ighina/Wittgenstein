"""Orchestrator helper: adjudicate (Step 5) and write audit/verdicts.json for paper 0003.
Lean states come from `math_v5_audit.py status`; informal reviews from adversary_*.json."""
from __future__ import annotations
import glob, json, os, subprocess, sys
from pathlib import Path

AD = Path(__file__).resolve().parent.parent
REPO = Path(r"C:\Users\Iacopo\Documents\Github\Wittgenstein")
claims = {c["claim_id"]: c for c in json.loads((AD / "audit/claims.json").read_text(encoding="utf-8"))["claims"]}
adv = {}
for f in sorted(glob.glob(str(AD / "audit/adversary_*.json"))):
    for r in json.loads(Path(f).read_text(encoding="utf-8"))["reviews"]:
        adv[r["claim_id"]] = r
audits = {}
for f in sorted(glob.glob(str(AD / "audit/statement_audit_*.json"))):
    d = json.loads(Path(f).read_text(encoding="utf-8"))
    for r in d.get("audits", d.get("verdicts", d.get("claims", []))):
        audits[r["claim_id"]] = r  # later batches override (successor versions)
env = dict(os.environ, PYTHONUTF8="1")
st = json.loads(subprocess.run([sys.executable, str(REPO / "scripts/math_v5_audit.py"), "status", "--audit-dir", str(AD)],
                               capture_output=True, env=env, cwd=REPO).stdout.decode("utf-8"))["claims"]

# Orchestrator decisions that differ from the default mapping -----------------------------------
SPECIAL = {
    "C03": dict(audit_status="ASSUMPTION_GAP", error_detected=True, confidence=0.70, severity="minor",
                category="Underspecified hypothesis (prime labelling)",
                exact_quote=r"\mathfrak{P}_2 := \sigma(\mathfrak{P}_1)",
                missing_hypothesis="Condition (iv) for degree 6 needs T = {p1, p2} with p2 the norm of sigma^4(P1) (same sigma^2-orbit as p1), as used in Lemma 4.1.4 / Cor 4.1.5; Theorem 1.1.1 (l. 32-33) leaves the labelling free and (4.1) fixes the opposite one (p2 = N sigma(P1)), under which (iv) becomes c != 0 mod p instead of a+b != 0 mod p.",
                reasoning_extra="Main degree-6 sufficiency also rests on C77 (proof gap, critical) and the degree-4 non-Galois case on C25 (proof gap). Witness parameters only (no explicit field)."),
    "C47": dict(audit_status="REVIEWED_ERROR", error_detected=True, confidence=0.75, severity="minor",
                category="Cross-statement inconsistency"),
    "C26": dict(audit_status="UNSETTLED", error_detected=False, confidence=None, severity=None,
                reasoning_extra="Rests on C25 (sigma|_k action for non-Galois D_8 case, proof gap). The adversary's flag (0.68) is inherited from C25, below the 0.7 bar for a separate finding."),
    "C62": dict(audit_status="UNSETTLED", error_detected=False, confidence=None, severity=None,
                reasoning_extra="Rests on C77: the §4.2.3 splitting step does not hold (two independent reviewers, B09 and B10). The proposition is not shown false; its proof does not stand. Reported once, on C77."),
    "C58": dict(audit_status="REVIEWED_ERROR", error_detected=True, confidence=0.80, severity="minor",
                category="Inconsistent conclusion",
                exact_quote=r"= (a+b+c)^3 + (a+b-c)^3 \equiv 0 \pmod{p}.",
                reasoning_extra="The determinant identity itself is PROVED in Lean (C59); the proof then states the criterion as '≡ 0 (mod p)', the opposite of the lemma's '≢ 0' (l. 769). Typo-level, statement correct."),
    "C59": dict(adv_override_ok=True),
    "C46": dict(audit_status="REFUTED", error_detected=True, confidence=0.85, severity="minor",
                refutation_basis="python",
                reasoning_extra="Python counterexample (case (i): Delta = Z/6 is abelian, centre = Delta, not <sigma^3>). Lean certification not obtained: the case-(i)-only statement was judged unfaithful in scope by the statement auditor; the conclusion that sigma^3 is complex conjugation still holds."),
    "C53": dict(audit_status="REVIEWED_ERROR", error_detected=True, confidence=0.80, severity="minor",
                reasoning_extra="Two Lean statements were rejected by the statement auditor; settled by the adversary's exhaustive check: for the 4x4 A' the ranks are 4/3/2, not 3/2/1 (correct only for the 3x3 block A). Conclusions of Cor 4.1.6 unaffected (C54)."),
    "C44": dict(audit_status="NOT_FORMALIZABLE", error_detected=False, confidence=None, severity=None,
                reasoning_extra="Table 1 is missing from the manuscript; the (2,2) case is a one-line sketch. The adversary's reconstruction (criterion a-b != 0) is consistent with Theorem 1.1.1."),
    "C97": dict(reasoning_extra="The inference at l. 1452 needs the second congruence (b^2-ac)+(c^2+ab) = 0 as well; it holds in §4.4, so the step is repairable (gap, not error)."),
    "C88": dict(reasoning_extra="Holds with k_inf defined by the right-hand side of (4.5); rests on C87 (equality in (4.5) refuted in Lean)."),
    "C78": dict(reasoning_extra="Rests on C87 ((4.5) refuted in Lean; the proof survives with k_inf defined by <J(gamma)gamma, xy^{-1}z, xy>)."),
    "C89": dict(reasoning_extra="Context: C91, C94, C96 are local misprints in its proof (minor)."),
    "C32": dict(reasoning_extra="Context: in the non-Galois (D_8) case the parameters a, b rest on C25 (proof gap)."),
    "C66": dict(reasoning_extra="Intended reading of the l. 881 congruence (a read as a^2); the as-printed version is C65, refuted in Lean."),
}

DEFAULT_LEAN_CONF = {"PROVED": 0.96, "REFUTED": 0.95}
verdicts = []
for cid, c in claims.items():
    a = adv.get(cid, {})
    s = st.get(cid, {})
    lean_state = s.get("state")
    audit_ok = s.get("audit") in ("FAITHFUL", "FAITHFUL_WITH_DEVIATIONS")
    sp = SPECIAL.get(cid, {})
    v = {"claim_id": cid, "channels": [], "deviations": [], "checks": [], "missing_hypothesis": None,
         "refutation_basis": None, "informal_review": a or None}
    if a:
        v["channels"].append("adversary")
        v["checks"] = list(a.get("checks") or [])[:10] if isinstance(a.get("checks"), list) else []
        if any("py" in str(x) for x in v["checks"]):
            v["channels"].append("python")
    au = audits.get(cid)
    if au and audit_ok:
        v["deviations"] = au.get("deviations") or []
    out = a.get("outcome")
    aconf = a.get("confidence") or 0.0
    defect = out in ("PROOF_DEFECT", "COUNTEREXAMPLE") and aconf >= 0.7
    reason = []
    if lean_state in ("PROVED", "REFUTED") and audit_ok:
        v["channels"].insert(0, "lean")
        if lean_state == "PROVED":
            v.update(audit_status="PROVED", error_detected=False, confidence=0.96, severity=None, category=None,
                     exact_quote=None)
            reason.append("Lean proof of the frozen statement compiles (standard axioms) and the independent statement audit found it faithful.")
            if defect and not sp.get("adv_override_ok"):
                reason.append("Adversary noted a defect elsewhere in the surrounding text: " + str(a.get("evidence", ""))[:300])
            if cid == "C59":
                reason.append("The adversary's note on l. 838 ('≡ 0' vs the lemma's '≢ 0') is reported on C58.")
        else:
            v.update(audit_status="REFUTED", error_detected=True, confidence=0.95,
                     severity=a.get("severity") or "minor", category=a.get("category") or "Counterexample",
                     exact_quote=a.get("exact_quote"), refutation_basis="lean")
            reason.append("Lean proof of the negation compiles on a statement the independent auditor found faithful.")
    else:
        if defect:
            v.update(audit_status="REVIEWED_ERROR", error_detected=True, confidence=min(aconf, 0.85),
                     severity=a.get("severity") or "minor", category=a.get("category"), exact_quote=a.get("exact_quote"))
        elif out == "CANNOT_REVIEW" or not a:
            v.update(audit_status="NOT_FORMALIZABLE", error_detected=False, confidence=None, severity=None,
                     category=None, exact_quote=None)
        else:
            v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=min(aconf, 0.85), severity=None,
                     category=None, exact_quote=None)
            if out in ("PROOF_DEFECT", "COUNTEREXAMPLE"):
                reason.append(f"Adversary flagged {out} at confidence {aconf} (< 0.7): recorded as context, not a finding.")
        if c.get("verification_target") == "lean" and lean_state:
            reason.append(f"Lean: statement state {lean_state}, audit {s.get('audit')}.")
        reason.append(f"Adversarial review: {out} (confidence {aconf}).")
    for k in ("audit_status", "error_detected", "confidence", "severity", "category", "exact_quote",
              "missing_hypothesis", "refutation_basis"):
        if k in sp:
            v[k] = sp[k]
    if sp.get("reasoning_extra"):
        reason.append(sp["reasoning_extra"])
    v["evidence"] = str(a.get("evidence") or "")[:2500]
    v["reasoning"] = " ".join(reason)
    if not v["error_detected"]:
        v["exact_quote"] = None
        if v["audit_status"] != "ASSUMPTION_GAP":
            v["severity"] = None
    verdicts.append(v)

summary = (
    "98 atomic claims extracted from a 1504-line Iwasawa-theory paper. 23 linear-algebra/congruence claims were given "
    "frozen Lean statements; 20 passed the independent statement audit (after one revision each for C53, C67, C92) (C15, C46, C53 were rejected and kept their "
    "informal/python verdicts). Lean proved the orbit computations (Lemmas 3.1.3, 3.1.8, 3.2.1, 4.1.4), determinant and "
    "|K| identities (Cor 4.1.6, Lemmas 4.1.7, 4.1.8), the Prop 2.4.1(ii) bound, and the mod-p lemmas (Lemma 4.2.2, 4.4.2, "
    "Remark 4.3.2, §4.3), and refuted two printed formulas: the l. 881 congruence 'a − ab + b^2' (typo for a^2) and "
    "equation (4.5) (the two subgroups agree only modulo (a+b)-th powers; the proof survives with the right-hand side). "
    "Everything resting on class field theory was reviewed adversarially only. Main findings: (1) the splitting step "
    "of §4.2.3 (l. 1093) cannot produce a Gal(N/k_cyc)-stable complement — two independent reviewers — so the proof "
    "of Proposition 4.2.1 (degree-6 sufficiency) does not stand as written; (2) in the non-Galois quartic (D_8) case "
    "the action of sigma|_k on Gal(k~/k) (Lemma 3.1.2) is asserted without justification; (3) the degree-6 prime "
    "labelling (4.1) contradicts Lemma 4.1.4/Cor 4.1.5, and Theorem 1.1.1 does not fix the labelling of T, under "
    "which condition (iv) changes; plus several misprints (ranks 3/2/1 for the 4x4 A', '≡ 0' at l. 838, row 2 of K', "
    "exponents in Lemma 4.4.3, 'unramified' at l. 1444, centre of Z/6). No Lean result contradicts a main theorem."
)
crit = [v for v in verdicts if v["error_detected"] and v.get("severity") == "critical" and (v.get("confidence") or 0) >= 0.7]
verdict = "CRITICAL_ERRORS" if crit else ("MINOR_ERRORS" if any(v["error_detected"] for v in verdicts) else "NO_ERRORS")
out = {"verdicts": verdicts, "verdict": verdict, "verdict_confidence": 0.7 if crit else 0.8, "summary": summary}
(AD / "audit/verdicts.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
from collections import Counter
print(verdict, Counter(v["audit_status"] for v in verdicts))
print("errors:", [(v["claim_id"], v["audit_status"], v.get("severity"), v.get("confidence")) for v in verdicts if v["error_detected"]])
