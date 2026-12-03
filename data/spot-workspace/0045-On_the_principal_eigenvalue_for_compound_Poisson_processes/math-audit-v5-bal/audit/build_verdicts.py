"""Builds verdicts.json for the 0045 audit from the adversary, auditor and prover outputs."""
import json, pathlib

H = pathlib.Path(__file__).parent
rev, aud = {}, {}
for f in sorted(H.glob("adversary_*.json")):
    for r in json.loads(f.read_text(encoding="utf-8"))["reviews"]:
        rev[r["claim_id"]] = r
for f in sorted(H.glob("statement_audit_*.json")):
    for a in json.loads(f.read_text(encoding="utf-8"))["audits"]:
        aud[a["claim_id"]] = a
claims = [c["claim_id"] for c in json.loads((H / "claims.json").read_text(encoding="utf-8"))["claims"]]

V = {}
def v(cid, status, err, conf, sev=None, cat=None, basis=None, reasoning="", evidence=None,
      channels=None, missing=None, quote="__adv__"):
    r = rev.get(cid, {})
    a = aud.get(cid, {})
    devs = a.get("deviations") or a.get("declared_deviations") or []
    if isinstance(devs, str):
        devs = [devs]
    q = r.get("exact_quote") if quote == "__adv__" else quote
    V[cid] = dict(claim_id=cid, audit_status=status, error_detected=err, confidence=conf,
                  severity=sev, category=cat, exact_quote=q if err else None,
                  evidence=evidence or r.get("evidence", ""), reasoning=reasoning,
                  channels=channels or (["adversary", "python"] if r.get("checks") else ["adversary"]),
                  refutation_basis=basis, missing_hypothesis=missing, deviations=devs,
                  checks=r.get("checks", []), informal_review=r)

RISK = " Rests on C16/(4.1), which is refuted (Lemma 4.5's limit is false), so the step is valid only conditionally."
LEAN = ["lean", "adversary"]

# ---- Errors -------------------------------------------------------------------------
v("C01", "REFUTED", True, 0.93, "critical", "Counterexample", "python",
  "Python (adversary A, independently re-run by the orchestrator): by (3.3), Q(t) = e^{-rt}<e^{rtK}1_D,1_D> "
  "with K f(x) = int_D j(y-x) f(y) dy, so -lim log Q/t = r(1-mu_1), mu_1 the top eigenvalue of K. The paper's "
  "alpha = <K1,1>/|D| is only the Rayleigh quotient at 1_D, so mu_1 >= alpha with equality iff int_D j(y-x)dy is "
  "constant on D. Witness d=1, D=(0,3), j=N(0,1), r=1: alpha=0.734293, mu_1=0.754040; true lambda_1=0.2460 vs "
  "the formula's 0.2657. The root cause is the proof of Lemma 4.5 (C15). Not formalizable in Lean (killed "
  "semigroups/eigenvalues absent from Mathlib), so the refutation is Python-based.",
  channels=["adversary", "python"])
v("C13", "REFUTED", True, 0.92, "critical", "Counterexample", "python",
  "The conditional survival probability equals K^{n+1}1(x)/K^n 1(x) -> mu_1, not alpha (Python, Gaussian example on "
  "(0,3): 0.754040 vs alpha 0.734293). Its second equality (j(x+u)) is separately refuted in Lean as C14.",
  channels=["adversary", "python"])
v("C16", "REFUTED", True, 0.9, "critical", "Counterexample", "python",
  "(4.1)'s upper bracket alpha+eps fails for eps < mu_1 - alpha: with eps=0.01 the conditional probability tends to "
  "0.75404 > alpha+eps=0.7443 (Python). Application of the false Lemma 4.5 (C13).",
  channels=["adversary", "python"])
v("C02", "REFUTED", True, 0.9, "critical", "Counterexample", "python",
  "(2.1) uses Theorem 2.1's formula (C01, refuted). Python witness d=1, D=D*=(-1/2,1/2), j=N(0,0.01), r=1: "
  "true lambda_1 = 0.03880 (also from the decay rate of Q) vs the middle term 0.07979, so both the '>=' and the "
  "'= lambda^{X*}(D*)' fail. The outer inequality lambda_1^X(D) >= lambda_1^{X*}(D*) remains true by [1] (C04).",
  channels=["adversary", "python"])
v("C15", "REVIEWED_ERROR", True, 0.85, "critical", "Misapplied result", None,
  "Adversary: Lemma 4.4 conditions only on {S_n in D}, but the numerator of l. 246 conditions on the whole path "
  "{S_1..S_n in D}; under that conditioning S_n tends to the quasi-stationary law proportional to the top "
  "eigenfunction of K, not to the uniform law. This is the invalid step behind C13, C16, C01, C02.")
v("C14", "REFUTED", True, 0.95, "minor", "Counterexample", "lean",
  "Lean: `¬ claim` compiles (verify REFUTED) on an audited-faithful statement. Witness E=R, mu=Lebesgue, D=(1,2), "
  "j=(1/2)1_[-1,1] (symmetric pdf): (1/|D|)int_D P_x(J_1 in D)dx = 1/2 but (1/|D|)int_D int_D j(x+u)du dx = 0. "
  "The integrand should be j(u-x); the two agree only for symmetric D. Python (adversary B) agrees with a second "
  "witness (19/20 vs 1/40). Minor in isolation (a sign slip), but it sits in the statement of Lemma 4.5.",
  channels=["lean", "adversary", "python"])
v("C37", "REFUTED", True, 0.85, "minor", "Counterexample", "python",
  "X_t has an atom at 0: P(X_t = 0) >= P(N_t = 0) = e^{-rt} > 0 (Monte Carlo 0.36727 vs e^{-1}), so "
  "p(t,x) is not a probability density of X_t; the n=0 term is the Dirac mass. Same reason makes the l. 87 "
  "transition-density assumption fail for compound Poisson processes (the identity (3.1) survives via the "
  "spectral theorem, C06).", channels=["adversary", "python"])
v("C12", "REVIEWED_ERROR", True, 0.8, "minor", "Invalid inference", None,
  "Replacing sup over D-x by sup over D-D (l. 214) needs x in D, while the lemma is stated for all x; locally "
  "repairable, the limit still holds (adversary, Python check).")
v("C26", "REVIEWED_ERROR", True, 0.75, "minor", "Algebraic manipulation", None,
  "The last display drops the factor 1/|A| (J/|A|, not J). The same factor is dropped on the D* side, so the "
  "equality comparison in Props 4.6/4.7 is unaffected (adversary, Python witness).")
v("C05", "REVIEWED_ERROR", True, 0.72, "minor", "Invalid inference", None,
  "The equality case is derived from the (false) Theorem 2.1 formula via (2.1); the conclusion is believed true "
  "up to null sets via the principal eigenfunction and strict Riesz, so the defect is in the proof, not the "
  "statement. Depends on C01/C02 (refuted).")

# ---- Lean PROVED ---------------------------------------------------------------------
for cid, note in [
    ("C09", "Exponential series over C; characteristic function of X_t and Lévy measure r·mu."),
    ("C18", "Series tail upper bound." + RISK),
    ("C19", "limsup step (rendered as eventually-bound for every delta>0)." + RISK),
    ("C20", "Series lower bound; in fact an equality." + RISK),
    ("C27", "Radius condition of Prop 4.6."),
    ("C29", "Radius condition of Prop 4.7."),
    ("C31", "|(D-y) cap A| = |D| when D-D subset A, y in D."),
    ("C32", "Exponential series of Prop 4.7."),
]:
    v(cid, "PROVED", False, 0.95, reasoning="Lean PASSED (standard axioms only) on a statement the independent "
      "auditor found faithful; adversary found no defect. " + note, channels=LEAN + (["python"] if rev.get(cid, {}).get("checks") else []))

# ---- Reviewed OK -----------------------------------------------------------------------
OK = {
    "C03": "", "C04": "True by [1]; the paper's own route through (2.1) is defective (reported on C02).",
    "C06": "Holds by the spectral theorem even though the assumed transition density does not exist for CPPs (C37).",
    "C07": "", "C08": "", "C10": "Mean zero and (for d>1) covariance normalisation implicit; only the value at 0 is used downstream.",
    "C11": "True given finite variance and integrable |phi|^k; those hypotheses of Lemma 4.3 are not in Condition 4.1 as printed (its item 2 is missing from the text).",
    "C17": "Valid chain-rule step given (4.1)." + RISK,
    "C21": "Elementary given its premise." + RISK,
    "C22": "", "C23": "", "C24": "Hypothesis |E| read as |D| (typo).", "C25": "", "C28": "", "C30": "",
    "C33": "", "C34": "", "C36": "", "C38": "",
}
for cid, note in OK.items():
    r = rev[cid]
    v(cid, "REVIEWED_OK", False, min(0.85, r.get("confidence", 0.7)),
      reasoning="Adversarial review completed its passes and found no defect. " + note)

v("C35", "ASSUMPTION_GAP", False, None,
  reasoning="Theorem 2.3's two lists of equivalent conditions (ll. 54-56) are absent from the manuscript, so the "
  "statement cannot be stated as written. Read as the lists of Props 4.6/4.7 (as its proof says), the "
  "adversary found the equivalences sound (C24, C25, C28, C30, C33).")

missing = [c for c in claims if c not in V]
assert not missing, missing
out = {
    "verdicts": [V[c] for c in claims],
    "verdict": "CRITICAL_ERRORS",
    "verdict_confidence": 0.9,
    "summary": (
        "38 claims. The main result, Theorem 2.1 (lambda_1 = r(1-alpha)), is false in general: the decay rate of the "
        "spectral heat content is r(1-mu_1), mu_1 the top eigenvalue of K f = int_D j(y-.) f, and alpha is only its "
        "Rayleigh quotient at 1_D (Python counterexample, independently re-run). The flaw is in the proof of Lemma 4.5 "
        "(conditioning on S_n in D confused with conditioning on survival of the whole path), so Lemma 4.5, (4.1) and "
        "the middle of (2.1) fail too, and Corollary 2.2's equality proof rests on them. Lean refuted the j(x+u) "
        "identity in Lemma 4.5 (C14) and proved the 8 elementary steps it was given (series bounds, limsup step, "
        "radius conditions, translation step, exponential series). Section 4.3 (Props 4.6/4.7, Theorem 2.3) survives "
        "the adversarial review apart from a dropped 1/|A| factor and typos; Theorem 2.3's equivalence lists are "
        "missing from the manuscript. Minor: X_t has an atom so p(t,x) is not its density. No disagreement between "
        "Lean and the adversary."),
}
(H / "verdicts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", len(V))
