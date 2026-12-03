import json, pathlib

AUD = pathlib.Path(__file__).resolve().parent.parent / "audit"
rev = {}
for b in "ABC":
    for r in json.loads((AUD / f"adversary_{b}.json").read_text(encoding="utf-8"))["reviews"]:
        rev[r["claim_id"]] = r
devs = {}
for f in AUD.glob("statement_audit_S*.json"):
    d = json.loads(f.read_text(encoding="utf-8"))
    for a in d.get("audits", d.get("verdicts", [])):
        devs[a["claim_id"]] = a.get("deviations") or []

PROVED = {
    "C02": "Lean proof of |I_s ∪ I_t| ≤ 2k (card_union_le).",
    "C05": "Lean proof: pigeonhole over the four colour classes of a proper 4-colouring gives an independent k-subset.",
    "C06": "Lean proof by strong induction on |A \\ I_m|: the Claim 1 token moves are legal whenever each I_m vertex has at most one I_s-neighbour.",
    "C09": "Lean proof: three vertices of C_Y with three of Y form a K_{3,3}, so K_{3,3}-freeness gives |C_Y| ≤ 2.",
    "C10": "Lean proof (omega).",
    "C17": "Lean proof via Mathlib's 2-colouring of acyclic graphs; the larger class has ≥ n/2 vertices.",
    "C18": "Lean proof (omega) of the l. 66-68 chain under |P| ≤ 3|X|, |X| ≤ 2k.",
    "C19": "Lean proof of |V(G)| = |X| + |C_1| + |C_2| + |C_3| (C_Y over V \\ X) and |V(G)| ≤ 40k under the stated bounds.",
    "C20": "Lean proof of Claim 5 in full generality (induction via a leaf; in fact ≤ k jumps suffice and max degree ≤ 2 is unused).",
    "C25": "Lean proof (omega) of the l. 92 arithmetic.",
}

def v(cid, status, err, conf, sev=None, cat=None, quote=None, ev="", reason="", ch=None,
      basis=None, miss=None, checks=None):
    r = rev.get(cid, {})
    return {
        "claim_id": cid, "audit_status": status, "error_detected": err, "confidence": conf,
        "severity": sev, "category": cat, "exact_quote": quote, "evidence": ev or r.get("evidence", ""),
        "reasoning": reason, "channels": ch or ["adversary"], "refutation_basis": basis,
        "missing_hypothesis": miss, "deviations": devs.get(cid, []),
        "checks": checks if checks is not None else r.get("checks", []), "informal_review": r,
    }

out = []
for cid, why in PROVED.items():
    out.append(v(cid, "PROVED", False, 0.96, ev=why,
                 reason=why + " Statement audited faithful by the independent auditor; adversary found no defect.",
                 ch=["lean", "adversary"]))

R = lambda c: rev[c]
out += [
    v("C23", "REFUTED", True, 0.9, "minor", "inequality_error", R("C23")["exact_quote"],
      reason="Lean proves ¬(∀ x k, x ≤ 2k → 12x + 2k < 24k + 2k) at x = 2, k = 1: the strict step fails when |X| = 2k (I_s ∩ I_t = ∅), "
             "the generic case. The first '<' is also an equality when P^1 = ∅. The bound |J_s| ≤ 26k survives with '≤' (or via |P| ≤ 3|X| − 6).",
      ch=["lean", "adversary", "python"], basis="lean"),
    v("C14", "REFUTED", True, 0.9, "minor", "false_claim", R("C14")["exact_quote"],
      reason="Python-verified planar counterexample (bipyramid over a cycle z_1…z_m with apexes y', y''): G[C_Y] is the cycle C_m, not a linear forest. "
             "N^Int(Y) is still a linear forest, so Claim 4 survives, but l. 96 inherits the defect (see C21). Not certified in Lean: planarity is not in Mathlib.",
      ch=["adversary", "python"], basis="python"),
    v("C24", "REFUTED", True, 0.85, "minor", "counting_error", R("C24")["exact_quote"],
      reason="The l. 92 accounting omits C_2 vertices that G' keeps (endpoints z^ℓ, z^r and non-Big interiors) but that are not in J_s ∪ J_t once the stopping rule fires. "
             "Python-verified planar instance with k = 2: |V(G')| = 17 > 11 = |X| + |C_1| + |J_s ∪ J_t ∪ J_m| + |C_3|. At most 4|P| ≤ 24k extra vertices, so O(k) survives but the stated 67k is unsupported.",
      ch=["adversary", "python"], basis="python"),
    v("C28", "REVIEWED_ERROR", True, 0.72, "critical", "proof_gap", R("C28")["exact_quote"],
      reason="P^2 case of Claim 7: Y_1 ∈ P^2 so both y_1', y_1'' hold tokens, and z_1' ∈ N^Int(Y_1) is adjacent to y_1'; the jump y_1'' → z_1' gives a non-independent set. "
             "The token on y_1' is never moved, and replaying σ instead leaves the base case unjustified. z_i', z_i'' are also said to lie in J_m although J_s supplies them (l. 80). "
             "This is the load-bearing case of the equivalence proof (Claim 7), so Theorem 1's proof is incomplete as written."),
    v("C21", "REVIEWED_ERROR", True, 0.8, "minor", "false_claim", R("C21")["exact_quote"],
      reason="'G[J_s ∪ J_t ∪ J_m] is a linear forest' is false: J_s contains endpoint vertices of several X-pairs (and all of C_Y for Y ∈ P^1, which can induce a cycle, C14); "
             "a verified planar instance has a triangle inside J_s. Repair: apply Claim 5 to the interiors only. Also cites Claim 4 where Claim 5 is meant.",
      ch=["adversary", "python"]),
    v("C29", "REVIEWED_ERROR", True, 0.7, "minor", "proof_gap", R("C29")["exact_quote"],
      reason="Cites Claim 4 for Claim 5; moving the z-tokens into J_m before the remaining tokens can be blocked by a J_m vertex adjacent to a remaining I_s token (described scenario, no planar witness). Reversing the order repairs it."),
    v("C26", "REVIEWED_ERROR", True, 0.6, "minor", "proof_gap", R("C26")["exact_quote"],
      reason="Rests on C28 (P^2 case fails as written), C21 and C29. Additionally, under the literal definition of C_Y (l. 11, over all of V(G)) the l. 78 construction can delete a vertex of I_s, making ISR-TJ(G', I_s, I_t) ill-posed; "
             "under the V \\ X reading the paper evidently intends (l. 72) this does not occur. The equivalence itself was not shown false.",
      ch=["adversary", "python"]),
    v("C12", "ASSUMPTION_GAP", True, 0.6, "minor", "missing_hypothesis", R("C12")["exact_quote"],
      reason="'f_0 contains exactly two vertices in C_Y' fails when |C_Y| = 1 (H_Y is the path y' z y''); the reason given (|f_0| ≥ 3) yields at least one. Holds for |C_Y| ≥ 2.",
      miss="|C_Y| ≥ 2"),
]

OK_NOTE = {
    "C01": "Adversary found the overall argument sound but resting on Claims 4-7; rests on C28 (REVIEWED_ERROR) and C24 (refuted 67k accounting) — the O(k) conclusion is not shown false.",
    "C03": "Adversary checked every step; brute force over 13.8M planar instances found no counterexample. Core steps C05, C06 PROVED in Lean.",
    "C04": "Contrapositive of Claim 1.",
    "C07": "Holds under both readings of C_Y; arithmetic C10 and |C_Y| ≤ 2 (C09) PROVED in Lean.",
    "C08": "Holds when C_Y ⊆ V \\ X (the reading the paper uses at l. 72); literal reading fails (cube example), noted as a notation ambiguity.",
    "C11": "Holds when C_Y ⊆ V \\ X; literal reading fails (|P| = 32 > 30 example), notation ambiguity of l. 11.",
    "C13": "Jordan-curve argument correct, with two small gaps a standard argument fills.",
    "C15": "Chain C16 + C18 + C19 holds (C18, C19 PROVED in Lean); uses that N^Int is a linear forest, which is true even though C14 is false.",
    "C16": "Holds; |∪(2 + |N^Int|)| on l. 63 is a notation slip for a sum. Uses C17 (PROVED).",
    "C22": "The bound needed (on interiors inside J_s) holds; the literal wording over the whole P^1 interior union does not.",
    "C27": "P^1 case sound: each J_1 vertex has at most one I_s-neighbour, so the Claim-1 moves (C06, PROVED) apply.",
}
for cid, note in OK_NOTE.items():
    c = min(R(cid)["confidence"], 0.85)
    out.append(v(cid, "REVIEWED_OK", False, c, reason=note))

out.sort(key=lambda x: x["claim_id"])
doc = {
    "verdicts": out,
    "verdict": "CRITICAL_ERRORS",
    "verdict_confidence": 0.65,
    "summary": (
        "29 claims. Lean settled 11 on independently audited statements: 10 PROVED (incl. Claim 5 in full generality, "
        "the Claim 1 pigeonhole and token-moving steps, |C_Y| ≤ 2 from K_{3,3}-freeness, 2α ≥ n for forests, and all bound arithmetic) "
        "and 1 REFUTED (C23, the strict step 12|X| + 2k < 24k + 2k fails at |X| = 2k). Python-verified counterexamples refute C14 "
        "(G[C_Y] need not be a linear forest — bipyramid) and the 67k accounting of l. 92 (C24). The adversary found the P^2 case of "
        "Claim 7's proof (C28) invalid as written (the base-case jump lands next to an occupied vertex), plus the false 'G[J_s∪J_t∪J_m] "
        "is a linear forest' (C21) and the misordered/misnumbered closing step (C29). The O(k) kernel size is not shown false; the "
        "equivalence proof (Claim 7) is incomplete as written. Planarity-dependent steps (Euler, embeddings, Jordan curve) were reviewed "
        "informally only. Notation: C_Y (l. 11) literally ranges over all of V(G), but l. 72 requires C_Y ⊆ V \\ X; Lean C19 adopts the latter."
    ),
}
(AUD / "verdicts.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "verdicts")
