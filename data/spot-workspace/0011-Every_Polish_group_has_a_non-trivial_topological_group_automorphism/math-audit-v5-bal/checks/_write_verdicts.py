import json, glob, os

here = os.path.dirname(os.path.abspath(__file__))
aud = os.path.join(here, '..', 'audit')
rev = {}
for f in glob.glob(os.path.join(aud, 'adversary_*.json')):
    for r in json.load(open(f, encoding='utf8'))['reviews']:
        rev[r['claim_id']] = r
audits = {}
for f in sorted(glob.glob(os.path.join(aud, 'statement_audit_*.json'))):
    for a in json.load(open(f, encoding='utf8'))['audits']:
        audits[a['claim_id']] = a  # later files (S3: C05/C21 v2) override
claims = json.load(open(os.path.join(aud, 'claims.json'), encoding='utf8'))['claims']


def devs(cid):
    a = audits.get(cid)
    return a.get('deviations', []) if a else []


PROVED = ['C01', 'C02', 'C03', 'C04', 'C05', 'C06', 'C09', 'C18', 'C19', 'C20', 'C25']
V = []
for c in claims:
    cid = c['claim_id']
    r = rev.get(cid, {})
    v = {"claim_id": cid, "deviations": devs(cid), "informal_review": r,
         "checks": r.get('checks', []), "missing_hypothesis": None,
         "exact_quote": None, "severity": None, "category": None}
    if cid in PROVED:
        v.update(audit_status="PROVED", error_detected=False, confidence=0.95,
                 channels=["lean", "adversary"],
                 evidence="Lean proof of the frozen statement compiles (standard axioms only); independent statement audit faithful.",
                 reasoning=f"Two keys: compiler PASSED and statement audit faithful. Adversary: {r.get('outcome')}.")
    elif cid == 'C21':
        v.update(audit_status="REFUTED", error_detected=True, confidence=0.95, severity="critical",
                 category="Invalid inference (proof of Theorem 1.1)", refutation_basis="lean",
                 channels=["lean", "adversary", "python"],
                 exact_quote=r"and extend it to a \(\mathbb{Z}_2\)-automorphism of \( H \) by setting \( \varphi(y) = y \) for \( y \in Y \)",
                 missing_hypothesis="span(Y) ∩ span{x_i} = {0}, i.e. Y ∪ {x_i} linearly independent; never stated or proved",
                 evidence=("A Lean proof of `¬ claim` compiles on the audited (v2) statement. In the Cantor group $\\mathbb Z_2^{\\mathbb N}$ "
                           "with $x_i=e_i$ ($i<3$) there is an open $U\\ni 0$ satisfying Lemma 2.3 (1) and (2) with $\\mathrm{span}(U)\\supseteq L$. "
                           "Every maximal independent $Y\\subseteq U$ then has $L\\subseteq\\mathrm{span}(Y)$, so a linear map fixing $Y$ is the identity on $L$ "
                           "and no non-trivial $\\varphi$ extends. Adversary: in any connected Boolean Polish group (e.g. the measure algebra) "
                           "$\\mathrm{span}(U)=G$ for every $U$, so the construction fails for every choice of $x_i$, $U$, $Y$."),
                 reasoning=("Lean REFUTED on a faithful statement, with the counterexample inside the paper's setting "
                            "(Boolean Polish group of size 𝔠, U as in Lemma 2.3, Y maximal). The proof of Theorem 1.1 is invalid at l. 112. "
                            "C18 only gives U ∩ L = {0}, not span(U) ∩ L = {0}. The theorem itself is not refuted."))
    elif cid == 'C24':
        v.update(audit_status="ASSUMPTION_GAP", error_detected=True, confidence=0.88, severity="minor",
                 category="Missing hypothesis / false as stated", refutation_basis="lean",
                 channels=["lean", "adversary", "python"],
                 exact_quote="A non-trivial Polish group cannot be uniquely homogeneous.",
                 missing_hypothesis="G has more than two elements (needed to invoke Theorem 1.1)",
                 evidence=("A Lean proof of `¬ claim` compiles. $\\mathbb Z/2$ with the discrete topology is a non-trivial Polish group, and it is "
                           "uniquely homogeneous: the only homeomorphism carrying $p$ to $q$ is the identity or the swap."),
                 reasoning=("Theorem 3.1 is false as stated for the two-element group. Its implicit proof goes through Theorem 1.1, which "
                            "assumes more than two elements. The statement audit found the translation faithful. Severity is minor because "
                            "adding 'more than two elements' repairs it. It also rests on C15, whose proof is broken (C21)."))
    elif cid == 'C15':
        v.update(audit_status="UNSETTLED", error_detected=False, confidence=0.0, channels=["lean", "adversary"],
                 evidence=("Lean was not attempted beyond a bounded assessment (FAILED). Adversary: PROOF_DEFECT. The statement is "
                           "believed true, but the paper's proof is broken at l. 112."),
                 reasoning=("Rests on C21, which is refuted in Lean, so the paper's construction of the automorphism is invalid. The statement "
                            "itself is not shown false (the adversary notes the measure algebra has non-trivial automorphisms), so no second "
                            "finding is recorded here; the error is reported on C21."))
    elif cid == 'C08':
        v.update(audit_status="REVIEWED_OK", error_detected=False,
                 confidence=min(0.85, r.get('confidence', 0.8)), channels=["lean", "adversary"],
                 evidence=("Lean FAILED because Mathlib lacks Raikov completeness of Polish groups. The adversary found no defect "
                           "(two-sided completeness of Polish groups makes the extension work)."),
                 reasoning="The statement audit found it faithful. Proof search is unsettled; the adversarial review is complete and found no defect.")
    else:
        dep = ""
        if cid in ('C22', 'C23'):
            dep = " Rests on C21, refuted: the map φ that this step is applied to need not exist."
        v.update(audit_status="REVIEWED_OK", error_detected=False,
                 confidence=min(0.85, r.get('confidence', 0.75)), channels=["adversary"],
                 evidence=r.get('evidence', ''),
                 reasoning=f"Adversarial review only ({r.get('outcome')}); target {c['verification_target']}." + dep)
    V.append(v)

out = {
    "verdicts": V, "verdict": "CRITICAL_ERRORS", "verdict_confidence": 0.85,
    "summary": ("28 claims. Lean settled 13 of the 16 formalised statements, each on an independently audited statement: "
                "11 proved (Prop 2.1, Lemma 2.3, the §2 remarks, proof steps C18–C20, the uniquely-homogeneous reduction C25) and 2 refuted. "
                "C21 is the extension step of the proof of Theorem 1.1 (l. 112). Defining φ on span{x_i} and as the identity on Y requires "
                "Y ∪ {x_i} to be independent. A Lean counterexample on the Cantor group shows this fails, so the main theorem's proof is invalid; "
                "the theorem itself is UNSETTLED. "
                "Theorem 3.1 is false as stated for the two-element group (Lean), because the hypothesis 'more than two elements' is missing. "
                "Lemma 2.2 (C08) is unsettled in Lean and reviewed OK. The remaining claims were reviewed OK informally.")}
json.dump(out, open(os.path.join(aud, 'verdicts.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(V), [(v['claim_id'], v['audit_status']) for v in V])
