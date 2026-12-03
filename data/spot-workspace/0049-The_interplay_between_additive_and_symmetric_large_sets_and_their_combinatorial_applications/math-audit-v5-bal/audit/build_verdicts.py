import json, pathlib, subprocess, sys, os
A = pathlib.Path(__file__).parent
REPO = pathlib.Path(r"C:\Users\Iacopo\Documents\Github\Wittgenstein")
paper = (A.parent.parent / "paper.md").read_text(encoding="utf-8")
claims = {c["claim_id"]: c for c in json.loads((A / "claims.json").read_text(encoding="utf-8"))["claims"]}
adv = {}
for f in sorted(A.glob("adversary_*.json")):
    for r in json.loads(f.read_text(encoding="utf-8"))["reviews"]:
        adv[r["claim_id"]] = r
env = dict(os.environ, PYTHONUTF8="1")
st = json.loads(subprocess.run([sys.executable, str(REPO / "scripts/math_v5_audit.py"), "status", "--audit-dir", str(A.parent)],
                               capture_output=True, text=True, env=env, cwd=REPO).stdout)["claims"]
sa = {}
for f in sorted(A.glob("statement_audit_*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    for r in d.get("audits", d.get("claims", d.get("results", []))):
        sa[r["claim_id"]] = r

def q(cid):
    r = adv.get(cid, {})
    eq = r.get("exact_quote")
    if eq and eq in paper:
        return eq
    return claims[cid]["key_quote"]

# decisions: cid -> (status, error, conf, severity, category, reasoning, missing_hyp)
D = {}
def put(cid, status, err, conf, sev=None, cat=None, why="", mh=None):
    D[cid] = (status, err, conf, sev, cat, why, mh)

ABS = ("t = h(0) is the absorbing (zero) element of (ℤ,⊙_t) (t ⊙_t y = t), and 0 that of (ℤ,·); the paper works on all of ℤ "
       "and never excludes it.")
# Lean-settled
put("C01", "REFUTED", True, 0.9, "minor", "Incorrect definition",
    "Lean refutes the displayed chain of Def 2.4 at n=2, j=1, X=(1,1): the ≤-indexed sum is 2, the sum over all nonempty G is 3. The first sum is the complete homogeneous polynomial (needs <), the second omits |G| = j. Later formulas use the standard e_j, so the slip is local.")
put("C04", "REFUTED", True, 0.75, "minor", "Incorrect integrality criterion",
    "Lean refutes at n=1, l=3, k=2, a=0: c = 0 ∈ ℤ although 3 ∤ k(k−1) = 2 (also n=3, a=0 gives c=2). For fixed n the criterion is l ∣ kⁿ−k. Alternate reading (c ∈ ℤ for every n) would be true; the statement audit noted this.")
put("C08", "REFUTED", True, 0.93, "minor", "False algebraic claim",
    "Lean refutes at l=1, k=0, where ⊙_{1,0} is ordinary multiplication and 0 has no inverse. (ℤ,⊙_{l,k}) is only a commutative semigroup (monoid iff l ∣ k−1); indeed l. 137 makes it isomorphic to (ℤ,·).")
put("C22", "REFUTED", True, 0.93, "critical", "Counterexample",
    "Lean refutes Theorem 3.5 at t=0, A={0}: {0} is syndetic in (ℤ,·) (F={0}, 0⁻¹A = ℤ) but finite, hence not additively piecewise syndetic. For general t, A={t} works. " + ABS + " The proof fails at C24 (needs s ≠ t).")
put("C20", "REFUTED", True, 0.92, "critical", "Missing case",
    "Lean refutes the load-bearing step of Theorem 3.3 at t=1, n=1, B=ℤ: n ⊙_t x = t(t+1)−tn+(n−t)x is constant when n = t, so n ⊙_t B = {t} is not piecewise syndetic. The proof excludes n = 0 (ℤ*) where it must exclude n = t.")
put("C23", "REFUTED", True, 0.9, "minor", "Invalid inference",
    "Lean refutes the set identity A = s ⊙_t (s⁻¹A) at t=0, s=2, A=ℤ (image 2ℤ). Only ⊇ holds; that suffices for the proof, so minor.")
put("C54", "REFUTED", True, 0.85, "minor", "Counterexample",
    "Lean refutes at A={0}: {0} is multiplicatively syndetic (hence PS) in ℤ but contains no non-degenerate A.P. True on ℕ or ℤ*, not on ℤ. Reading: A.P. with d ≠ 0 (with d = 0 the claim is trivial).")
put("C43", "REFUTED", True, 0.93, "minor", "Sign/arithmetic error",
    "Lean refutes: c ⊙_{1,−1} d = cd − c − d + 2, not cd + c + d (at a=b=c=d=0 the two equations differ). The equation a+b = 2(cd+c+d) is the case l = 1, k = +1, which the theorem also covers, so the stated PR conclusion survives; the specialisation is wrong.")
put("C46", "REFUTED", True, 0.93, "minor", "Sign/arithmetic error",
    "Lean refutes z ⊙_{1,−1} w = z + w + zw (z=w=0: 2 ≠ 0). The headline equation of the abstract corresponds to l = 1, k = +1, not k = −1. The PR conclusion for z + w + zw is still covered by k = 1.")
put("C26", "REFUTED", True, 0.88, "critical", "Counterexample",
    "Theorem 4.2 fails: {t} is ⊙_t-syndetic (t⁻¹{t} = ℤ) hence ⊙_t-PS, yet contains no non-degenerate A.P. " + ABS + " The proof inherits C54. Reading: A.P. with d ≠ 0.")
put("C38", "REFUTED", True, 0.9, "critical", "Counterexample",
    "Theorem 4.8(1)(b) fails: for l=−1, k=0 (a⊙b = −ab) the set {0} is ⊙-syndetic but not additively syndetic (Lean). The adversary also gives a counterexample for l=2, k=3 (a ⊙-syndetic set with unbounded gaps). The proof cites Thm 3.5, which only claims piecewise syndetic.")
put("C35", "ASSUMPTION_GAP", True, 0.85, "minor", "Missing hypothesis",
    "Theorem 4.8(1) (syndetic) fails for l = −1 (allowed: −1 ∣ k−1, −1 ≠ 1) and n = k, where ln+k = 0 and n ⊙ A = {k}. Lean refutes at l=−1, k=0, n=0, A=ℤ. True for |l| ≥ 2.", "l ≠ −1 (equivalently ln + k ≠ 0; |l| ≥ 2)")
put("C36", "ASSUMPTION_GAP", True, 0.85, "minor", "Missing hypothesis",
    "Piecewise-syndetic half of Theorem 4.8(1): same witness (Lean, l=−1, k=0, n=0, A=ℤ → {0}).", "l ≠ −1 (|l| ≥ 2)")
put("C39", "ASSUMPTION_GAP", True, 0.82, "minor", "Missing hypothesis",
    "Theorem 4.8(2) fails for l = −1: k is absorbing, {k} is ⊙-PS and has no non-degenerate A.P. (Lean at l=−1, k=0, A={0}). True for |l| ≥ 2.", "l ≠ −1 (|l| ≥ 2)")
# informal
put("C16", "REVIEWED_ERROR", True, 0.85, "critical", "Misapplied result",
    "The cited fact cl(K(βℤ,+)) ∩ K(βℤ,·) ≠ ∅ is false on ℤ: the principal ultrafilter at 0 is a zero of (βℤ,·), so K(βℤ,·) = {e_0}, while cl K(βℤ,+) ⊆ βℤ∖ℤ. The result of [4] is for βℕ. The derived disjointness K(⊕t) ∩ K(·) = ∅ is true.")
put("C17", "REVIEWED_ERROR", True, 0.85, "critical", "Counterexample",
    "Theorem 3.3 is false for every t: K(βℤ,⊙_t) = {e_t} (t absorbing), and e_t ∉ cl K(βℤ,+) ⊆ βℤ∖ℤ, so E_t = ∅. The t = 0 case rests on the misquoted C16; the t ≠ 0 case rests on C18/C20.")
put("C18", "REVIEWED_ERROR", True, 0.85, "critical", "Missing case",
    "cl(K(βℤ,+)) is not a left ideal of (βℤ*,⊙_t) for t ≠ 0: p = e_t ∈ βℤ* gives e_t ⊙_t q = e_t ∉ cl K. ℤ* is not even closed under ⊙_t (1 ⊙_2 4 = 0). Lean-certified core step: C20.")
put("C24", "REVIEWED_ERROR", True, 0.85, "critical", "Missing hypothesis",
    "Needs s ≠ t: for s = t, (s−t)·C = {0} is not central, and s = t can be forced (A = {t}, F = {t}). This is where Theorem 3.5 (C22, refuted) fails.", "s ≠ t")
put("C29", "REVIEWED_ERROR", True, 0.72, "minor", "Algebraic manipulation",
    "As printed, 'a + (1/n)P(d) ∈ n⁻¹A' and 'n ⊙_t (a+P(d)) = c + P(d)' are wrong (residual (t+1−n)f(d)/(t−n)); the intended step uses 1/(n−t) and yields c + f(d) (C19). '⊆ p' should be '∈ p'. Theorem 4.3 itself survives.")
put("C33", "REVIEWED_ERROR", True, 0.75, "minor", "Invalid inference",
    "From A−t ∈ h̃(p) one gets (t+FS_{−t}(y)) ∪ (t+σ_{−t}(z)) ⊆ A, not ⊆ A−t, and Thm 3.4 is applied with ⊕_t, ⊙_t where ⊕_{−t}, ⊙_{−t} are meant. Moreover the p chosen at l. 257 does not exist on ℤ (C16).")
put("C37", "REVIEWED_ERROR", True, 0.85, "minor", "Counterexample",
    "For l = −1, e_k is a left zero of (βℤ,⊙_{l,k}), e_k ⊙ q = e_k ∉ cl K(βℤ,+); Thm 4.8 uses all of βℤ, unlike Thm 3.3.", "l ≠ −1")
put("C40", "REVIEWED_ERROR", True, 0.8, "minor", "Counterexample",
    "For l = −1, e_k ⊙ q = e_k, which is not in L (non-degenerate patterns). Thm 4.3 restricted the left factor to βℤ∖ℤ; Thm 4.8(3) does not.", "l ≠ −1")
put("C42", "REVIEWED_ERROR", True, 0.72, "minor", "Misapplied result",
    "The proof cites Thm 4.8 (which assumes l ≠ 1) for all l ∣ k−1, including its own special case l = 1. For l = ±1 the ultrafilter p ∈ cl K(βℤ,+) ∩ E(K(βℤ,⊙)) does not exist (absorbing element). The statement itself remains true.")
put("C44", "REVIEWED_ERROR", True, 0.8, "critical", "Counterexample",
    "Theorem 4.11 fails for l = ±1, where ⊙_{l,k}-central sets are exactly the sets containing the absorbing element; the adversary gives G, H and a 2-colouring with no monochromatic joined solution (l=−1, k=0; same for l=1, k=0). The proof picks p from an empty set (C17).", "|l| ≥ 2")
put("C51", "REVIEWED_ERROR", True, 0.75, "minor", "Counterexample",
    "With Def 2.1's injective sequences Hindman's theorem fails for finite (or null) semigroups; the cited theorem needs repetition allowed or S suitable.")
put("C52", "REVIEWED_ERROR", True, 0.7, "minor", "Counterexample",
    "The principal ultrafilter at 0 is idempotent in (βℤ,+) and (βℤ,·), and its member {0} contains no IP set of an injective sequence; needs nonprincipal idempotents.", "nonprincipal idempotent")
# ok / gap
ok = {"C02": None, "C03": None, "C05": None}
put("C13", "ASSUMPTION_GAP", False, None, None, "Missing statement",
    "The statement of Theorem 3.1 is not printed; part 3 is only said to be 'similar'. Under the natural reading (A multiplicatively PS ⇒ A+t PS in (ℤ,⊙_t)) the adversary found it true by the isomorphism h.")
put("C49", "ASSUMPTION_GAP", False, None, None, "Undefined notation",
    "⊕_{l,k} is never defined, x and y are not among the system's variables, l and k are unquantified; the claim cannot be stated faithfully.")
for cid, conf, extra in [("C15", 0.85, ""), ("C21", 0.75, " Both sides are empty on ℤ since E(K(βℤ,·)) = {e_0} (see C16)."),
                         ("C25", 0.8, ""), ("C27", 0.7, ""), ("C28", 0.75, ""), ("C30", 0.6, " On ℤ its hypothesis set is empty (C16), so it is vacuous; the literal 'member of ℤ' in the Rado-family definition is a typo for 𝓕."),
                         ("C31", 0.55, " Does not follow from the statement of Thm 4.5 as printed (needs a variant of its proof); t unbound; vacuous on ℤ."),
                         ("C32", 0.75, " True by reduction to monochromatic FS ∪ FP; its printed proof is defective (C33) and picks p from an empty set."),
                         ("C53", 0.85, ""), ("C41", 0.85, ""), ("C45", 0.6, " Conclusion survives by transport from ℕ; the proof via Thm 4.11 breaks for l = ±1 (C44)."),
                         ("C47", 0.85, ""), ("C48", 0.7, " Its derivation inherits the wrong parameter of C46 (valid as the k = +1 case).")]:
    r = adv[cid]
    put(cid, "REVIEWED_OK", False, min(conf, 0.85), None, None,
        "Adversarial review found no defect in the statement." + extra)

verdicts = []
for cid, c in claims.items():
    s = st.get(cid, {}).get("state")
    if cid in D:
        status, err, conf, sev, cat, why, mh = D[cid]
    elif s == "PROVED":
        status, err, conf, sev, cat, why, mh = "PROVED", False, 0.95, None, None, "Lean proof of the frozen statement compiles; independent statement audit faithful.", None
    else:
        status, err, conf, sev, cat, why, mh = "UNSETTLED", False, None, None, None, "Formalised; Lean did not settle it.", None
        if cid in adv and adv[cid]["outcome"] == "NO_DEFECT_FOUND":
            status, conf = "REVIEWED_OK", min(adv[cid]["confidence"], 0.85)
            why = "Lean proof not completed; adversarial review (symbolic check) found no defect."
    lean_state = s
    if status == "REFUTED" and s != "REFUTED":
        if cid in ("C26", "C38"):
            status = "REVIEWED_ERROR" if s != "REFUTED" else status
            conf = min(conf, 0.85)
            why += " (Lean certification not completed; refutation basis: python/informal.)"
    if status in ("ASSUMPTION_GAP",) and err and s != "REFUTED":
        why += " (Lean certification not completed.)"
    channels = ["adversary"] + (["lean"] if s in ("PROVED", "REFUTED") else [])
    a = sa.get(cid, {})
    v = {"claim_id": cid, "audit_status": status, "error_detected": err, "confidence": conf,
         "severity": sev if err else None, "category": cat,
         "exact_quote": q(cid) if err else None,
         "evidence": adv.get(cid, {}).get("evidence", ""), "reasoning": why, "channels": channels,
         "refutation_basis": ("lean" if s == "REFUTED" else ("informal" if err else None)),
         "missing_hypothesis": mh, "deviations": a.get("deviations", []),
         "checks": adv.get(cid, {}).get("checks", []), "informal_review": adv.get(cid)}
    verdicts.append(v)

# dependency notes
refuted = {v["claim_id"] for v in verdicts if v["error_detected"]}
for v in verdicts:
    deps = [d for d in claims[v["claim_id"]]["depends_on"] if d in refuted]
    if deps:
        v["reasoning"] += " Rests on " + ", ".join(deps) + " (error found there)."

out = {"verdicts": verdicts, "verdict": "CRITICAL_ERRORS", "verdict_confidence": 0.9,
       "summary": ("53 claims inventoried; 26 formalised in Lean with independently audited statements. "
                   "The recurring defect: the paper transfers results about (ℕ,·) to (ℤ,·) and (ℤ,⊙_t) without excluding the absorbing "
                   "element (0, resp. t; for ⊙_{l,k} with l = −1, k). Consequences: Theorem 3.5 is false (Lean: {t} is ⊙_t-syndetic, not additively PS); "
                   "the key step of Theorem 3.3 is false (Lean: n = t ∈ ℤ*), and Theorem 3.3 itself fails since K(βℤ,⊙_t) = {e_t}; the cited "
                   "cl K(βℤ,+) ∩ K(βℤ,·) ≠ ∅ is false on ℤ; Theorem 4.2 fails; Theorem 4.8(1),(2) fail at l = −1 and 4.8(1)(b) fails outright; "
                   "Theorem 4.11's proof picks an ultrafilter from an empty set for l = ±1. Also: (ℤ,⊙_{l,k}) is not a group (Lean); "
                   "the l = 1, k = −1 specialisations in Thm 4.10 and Cor 4.12 (and the abstract) are sign errors (Lean; correct parameter k = +1); "
                   "Def 2.4's display is wrong (Lean); the l. 106 integrality criterion is wrong for fixed n (Lean). "
                   "Lean proved the algebraic identities (ring isomorphism h, closed form of ⊙_{l,k}, integrality for n = 2, n ⊙_t x formula), "
                   "Thm 3.1(1),(2) and Thm 3.2 in their elementwise form. Ultrafilter-level claims were reviewed informally only.")}
(A / "verdicts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
from collections import Counter
print(Counter(v["audit_status"] for v in verdicts))
print({k: v.get("state") for k, v in st.items() if v.get("state") not in ("PROVED", "REFUTED")})
