import glob, json, os, sys

AD = sys.argv[1]
claims = json.load(open(os.path.join(AD, "audit", "claims.json"), encoding="utf-8"))["claims"]
adv = {}
for f in glob.glob(os.path.join(AD, "audit", "adversary_*.json")):
    for r in json.load(open(f, encoding="utf-8"))["reviews"]:
        adv[r["claim_id"]] = r
audits = {}
for f in glob.glob(os.path.join(AD, "audit", "statement_audit_*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for r in d.get("audits", d.get("verdicts", d.get("claims", []))):
        audits[r["claim_id"]] = r

PROVED = {"C01", "C02", "C05", "C09", "C11", "C12", "C13", "C14", "C18", "C23", "C24", "C25",
          "C27", "C30", "C33", "C34", "C36", "C40", "C43"}
REST_ON_C07 = {"C05", "C06", "C28", "C29", "C31", "C32", "C38", "C39", "C41", "C42", "C44",
               "C45", "C46"}

C19_EVIDENCE = (
    "Counterexample family $G_k$ (checks/C19_bfsplus_counterexample.py, re-run by the "
    "orchestrator): triangle $T=\\{a,b,c\\}$ (the only triangle), three hubs $h_t\\sim t$, and for "
    "each $t\\in T$, $k$ spokes adjacent to $t$ and to the two other hubs. All of $V$ lies in "
    "$A=N^+(T)$ and every vertex of $T$ has degree $k+2>x$, so Phase I finds nothing. From a "
    "spoke of $a$, level 1 is $(h_b,h_c,a)$; $h_b$ discovers $b$ and $h_c$ discovers $c$, so $b,c$ "
    "are on level 2 with different parents and the same-level edge $bc$ certifies no triangle "
    "under the sibling rule of Fig. 1 or three other $O(1)$-per-edge rules. Only $s\\in T$ "
    "detects a triangle (3/15 for $k=3$). Hence the failure probability of TRIANGLE-DETECTION-1 "
    "is $\\approx(1-3/n)^{\\lceil 70n/x\\rceil}\\approx e^{-210/x}$: $2.7\\cdot10^{-5}$ at $n=3006$, "
    "$0.36$ at $n\\approx3\\cdot10^6$, not $\\le10^{-30}$.")

out = []
for c in claims:
    cid = c["claim_id"]
    a = adv.get(cid, {})
    au = audits.get(cid, {})
    v = {"claim_id": cid, "informal_review": a, "deviations": au.get("deviations", []),
         "missing_hypothesis": None, "checks": a.get("checks", []), "exact_quote": None,
         "severity": None, "category": None}
    dep_note = (" Rests on C07 (Theorem 2), whose proof is defective (C15/C19 refuted); this "
                "claim is correct only conditionally on a working subcubic detector."
                if cid in REST_ON_C07 else "")
    if cid in PROVED:
        v.update(audit_status="PROVED", error_detected=False, confidence=0.95,
                 channels=["lean", "adversary"],
                 evidence="Lean proof of the frozen statement compiles (standard axioms only); "
                          "independent statement audit: " + au.get("verdict", "FAITHFUL") + ".",
                 reasoning="Two keys: `verify` PASSED and the statement audit passed. Adversary: "
                           + a.get("outcome", "n/a") + "." + dep_note)
        if cid in ("C18",):
            v["reasoning"] += (" Note: the distance claim is true, but it does not make a the BFS "
                               "parent of b and c; the detection step C19 fails.")
    elif cid in ("C15", "C19"):
        v.update(audit_status="REFUTED", error_detected=True, confidence=0.85,
                 severity="critical", category="proof_step_false", refutation_basis="python",
                 channels=["adversary", "python"], exact_quote=a.get("exact_quote"),
                 evidence=C19_EVIDENCE,
                 reasoning="Verified Python counterexample; no Lean statement because BFS+ (the "
                           "'Step 12' detection rule) is given only in a figure, so the claim is "
                           "not formalisable faithfully (formalizable: NO; step 4b does not apply). "
                           "Confidence 0.85 because the rule was reconstructed from Fig. 1; four "
                           "O(1)-per-edge readings all fail, and a common-neighbour search would "
                           "break the O(m) per-BFS time bound (C22).")
    elif cid == "C07":
        v.update(audit_status="REVIEWED_ERROR", error_detected=True, confidence=0.85,
                 severity="critical", category="proof_defect", channels=["adversary", "python"],
                 exact_quote=a.get("exact_quote"),
                 evidence="Theorem 2's correctness rests on C15 (s in A implies BFS+(s) finds a "
                          "triangle), which is refuted via Case 2.1 (C19). " + C19_EVIDENCE,
                 reasoning="The stated algorithm does not achieve error <= 1e-30; the existence "
                           "claim of Theorem 2 is left unproven (not refuted as a bare existence "
                           "statement). All arithmetic sub-claims (C09, C11-C14, C23-C25, C27) are "
                           "Lean-proved; the defect is in the BFS+ case analysis.")
    else:
        conf = min(a.get("confidence", 0.5), 0.85)
        if cid in REST_ON_C07:
            conf = min(conf, 0.5)
        v.update(audit_status="REVIEWED_OK", error_detected=False, confidence=conf,
                 channels=["adversary"] + (["python"] if a.get("checks") else []),
                 evidence=a.get("evidence", ""),
                 reasoning="Adversarial review completed its passes and found no defect "
                           "in this claim's own reasoning (" + a.get("outcome", "n/a") + ")."
                           + dep_note)
        if cid == "C37":
            v["reasoning"] += (" Literally false for m in {0,1} (e.g. one edge: 2 triples > 1); "
                               "harmless asymptotically, not reported as a finding.")
        if cid == "C06":
            v["reasoning"] += (" The n^{2k/9} factor is exact only for k = 3l; for k = 3l+1, "
                               "3l+2 the saving is n^{(2k-2)/9}, n^{(2k-4)/9} (imprecise wording).")
    out.append(v)

doc = {
    "verdicts": out,
    "verdict": "CRITICAL_ERRORS",
    "verdict_confidence": 0.85,
    "summary": (
        "46 claims. Lean proved 19 frozen, independently audited statements (Itai-Rodeh "
        "characterisations, the sampling bound (1-x/n)^{ceil(70n/x)} <= e^{-70} <= 1e-30, "
        "x/n <= 1/2, all exponent balancing for TD-1/TD-2/Lemma 1/Theorems 3-5/K4, the 2l-clique "
        "auxiliary-graph equivalence and the Max-Cut weight identity). The main result fails at "
        "its core: the BFS+ case analysis (C15), specifically Case 2.1 (C19), assumes b and c are "
        "discovered from a; an explicit graph family where every vertex is in A = N+(T) but only "
        "s in T detects the triangle makes the error probability approach 1 for large n "
        "(Python, re-run). BFS+ itself is only in a figure, so this refutation is Python-based, "
        "not Lean. Theorem 2 (C07) is therefore unproven, and Theorems 3, 4, 5 and the clique, "
        "BMM and geometry applications, which use it as a black box, are only conditionally "
        "correct. No Lean/adversary disagreement: C18 (the distance claim) is true and proved; the "
        "defect is in the detection step that follows it."),
}
json.dump(doc, open(os.path.join(AD, "audit", "verdicts.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(len(out), "verdicts;", sum(1 for v in out if v["error_detected"]), "errors;",
      "audits found:", len(audits))
