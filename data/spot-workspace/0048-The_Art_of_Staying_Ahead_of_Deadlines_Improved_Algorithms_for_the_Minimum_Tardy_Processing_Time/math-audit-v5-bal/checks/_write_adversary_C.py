import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(os.path.dirname(AUD), "paper.md"), encoding="utf-8").read()


def nd(cid, conf, restate, attack, steps, ledger, cross, hint, note, checks=None, alt=None, evidence=""):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": evidence, "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": checks or [], "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                                               "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": alt or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


R = []
R.append(nd("C01", 0.85,
  "1||sum p_j U_j is NP-hard, contains Subset Sum (all d_j = target t); Lawler-Moore (1969) solves it in O(nP).",
  "Subset Sum (w_i, t) -> jobs p_i = w_i, d_i = t: feasible early sets are exactly subsets with sum <= t, so maximising early processing time decides Subset Sum (weak NP-hardness). Lawler-Moore DP: n stages over [0..P], O(nP). 1969 + 55 = 2024, consistent.",
  "No proof (cited). OK.", "No hypotheses.",
  "Consistent with C21 (reduction from Subset Sum) and C05 (DP over [0..P]).",
  "unclear", "Citation/complexity claim; only the Subset Sum reduction is formalisable.",
  evidence="Standard facts; reduction from Subset Sum with common deadline $t$ is immediate."))
R.append(nd("C02", 0.75,
  "Literature: [2] O~(P^{7/4}) via skewed convolution; [8,11] O~(P^{7/5}); [5] randomized O(P log P), deterministic O(P log^{1+o(1)} P), optimal up to lower-order factors under SETH / Set Cover Hypothesis.",
  "Matches the literature as I know it: Bringmann et al. (ICALP 2020) O~(P^{7/4}); Klein-Polak-Rohwedder (SODA 2023) and Schieber-Sitaraman (WADS 2023) O~(P^{7/5}); Fischer-Wennmann (ICALP 2024) O~(P), log factors consistent with Lemma 3.1 (O(log s) / O(log^{1+o(1)} s) per op times O(P) ops). Lower bound via Subset Sum (SETH / Set Cover Hypothesis) through the C01 reduction. Nothing contradicts.",
  "No proof (cited).", "None.", "Consistent with Lemma 3.1 (C09) and the abstract (l. 3).",
  "unclear", "Citation claim; nothing to formalise."))
R.append(nd("C03", 0.75,
  "Literature: [2] gives O~(min{P*D#, P+D}) with D# the number of distinct deadlines and D their sum; [8] gives O~(n + p_max^3); [5] leaves open O~(n+d_max) and O~(n+p_max).",
  "Matches Bringmann et al. (O~(P*D#), O~(P+D)) and Klein-Polak-Rohwedder (O~(n+p_max^3)). Symbol printed 'D#' in the bound and '#D' in the gloss: notation slip only.",
  "No proof (cited).", "None.", "C21 restates the open O~(n+p_max) question consistently.",
  "unclear", "Citation claim; '#D' vs 'D#' is a notation slip, not an error.",
  alt=["'#D' and 'D#' denote the same quantity (number of distinct deadlines); claim fine under this reading."]))
R.append(nd("C17", 0.8,
  "m machines, deadlines sorted; S_0 = {0^m}, S_j = S_{j-1} ∪ ⋃_k {s + p_j e_k : s ∈ S_{j-1}, s_k + p_j <= d_j} (DP not printed; reconstructed from l. 72-74). A schedule with total early processing time t exists iff some s ∈ S_n has s_1+...+s_m = t.",
  "Brute force over all assignments job -> machine or tardy with EDF per machine, m ∈ {1,2,3}, n <= 5, p ∈ [0..6], d ∈ [0..8], 3000 random sorted instances: DP set equals the set of feasible load vectors every time (checks/C18_C19_multimachine.py: 'trials 3000 bad 0'). Checking only coordinate k is enough because other coordinates come from S_{j-1}, already checked against earlier (smaller) deadlines.",
  "Cited [9]; reconstruction verified computationally. OK.",
  "Sorted deadlines (EDF, l. 19) and non-negative integer data: standing assumptions, both used.",
  "Consistent with C04/C05 for m = 1.",
  "prove", "Induction on j: S_j = load vectors of feasible per-machine-EDF assignments of jobs 1..j; needs d sorted.",
  checks=["checks/C18_C19_multimachine.py"],
  evidence="`trials 3000 bad 0` (DP set == brute-force feasible load vectors)."))
R.append(nd("C18", 0.9,
  "Multi-machine sets (C17 reconstruction), S~_j = ⋃_k ((S_{j-1} ∩ {y_k + p_j <= d_j}) + p_j e_k), S_j = S~_j ∪ S_{j-1}: for each x ∈ [0..d_max]^m, |{j ∈ [n] : x ∈ S~_j \\ S_{j-1}}| <= 1.",
  "If x ∈ S~_j \\ S_{j-1} then x ∈ S_j ⊆ S_{j'-1} for all j' > j (monotone), so x ∉ S~_{j'} \\ S_{j'-1}. Computation: max multiplicity 1 in all 3000 random instances.",
  "'once x ∈ S~_j \\ S_{j-1}, then x ∈ S_j,...,S_n': OK by S_j ⊇ S_{j-1}; conclusion <= 1: OK.",
  "Uses only monotonicity S_j ⊇ S_{j-1}, true by definition.",
  "Same argument as C12 (single machine); consistent.",
  "prove", "Monotonicity S_{j-1} ⊆ S_j plus finite counting.",
  checks=["checks/C18_C19_multimachine.py"],
  evidence="Max per-point insertion multiplicity = 1 in every trial (`bad 0`)."))
R.append(nd("C19", 0.9,
  "sum_{j ∈ [n]} |S~_j \\ S_{j-1}| <= (d_max+1)^m for the multi-machine sets.",
  "Needs S~_j ⊆ [0..d_max]^m: coordinate k has y_k + p_j <= d_j <= d_max; others lie in S_{j-1} ⊆ [0..d_{j-1}]^m. Then double counting + C18. Random check: total insertions <= (d_max+1)^m in 3000 instances, m = 1..3 (bad 0). Boundary d_max = 0: S stays {0}, 0 insertions <= 1.",
  "Double-counting equality: OK given S~_j ⊆ [0..d_max]^m (unstated, true by trimming); <= (d_max+1)^m: OK by C18.",
  "Uses trimming (containment in the box) and C18; integrality standing.",
  "Consistent with Lemma 3.2 (m = 1).",
  "prove", "Double counting over the finite box [0..d_max]^m using C18 and S~_j ⊆ box.",
  checks=["checks/C18_C19_multimachine.py"],
  evidence="Random search: no instance with insertions > (d_max+1)^m."))
R.append({"claim_id": "C20", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.7,
  "severity": "critical", "category": "Invalid inference",
  "defect_location": "Section 4, l. 92 (single-machine analogue: l. 52, 54, 68 = claims C11/C15): running time inferred from the insertion bound of Lemma 4.1 / 3.2 alone",
  "exact_quote": "The rest of the algorithm, in particular the adapted multi-dimensional dynamic string data structure, remains the same as in Fischer and Wennmann [5].",
  "evidence": (
    "The claim $\\tilde O(n+d_{\\max}^m)$ rests on Lemma 4.1, which bounds only the number of *insertions* $\\sum_j|\\tilde S_j\\setminus S_{j-1}|$. "
    "The merge is 'a bit-wise OR ... implemented in the same way as by Fischer and Wennmann' (l. 52), i.e. locating the positions where $x_{\\tilde S_j}$ and $x_{S_{j-1}}$ differ (LCE queries); its cost is the number of mismatches $|\\tilde S_j\\,\\triangle\\,S_{j-1}|$. "
    "In FW's untrimmed setting $|S+p|=|S|$, so mismatches $=2\\cdot$insertions (hence their $2P+1$, l. 54). After the paper's trimming $|\\tilde S_j|=|L_{j-1}|\\le|S_{j-1}|$, and the old-only part $S_{j-1}\\setminus\\tilde S_j$ (containing $R_{j-1}$) is not bounded by insertions. "
    "Instance (m = 1, the base case of Section 4 and Section 3): jobs $(q,D)$ for $q\\in(D/2..D]$ build $S=\\{0\\}\\cup(D/2..D]$, then $10D$ jobs $(D/2,D)$. checks/C20_merge_mismatches.py:\n"
    "```\nD=20 n=210 insertions=11 (<= D+1=21) mismatches=2067 window_mismatches=1812\n"
    "D=40 n=420 insertions=21 (<= D+1=41) mismatches=8232 window_mismatches=7622\n"
    "D=80 n=840 insertions=41 (<= D+1=81) mismatches=32862 window_mismatches=31242\n```\n"
    "Mismatches grow as $\\Theta(n\\,d_{\\max})$ even restricted to the window $[p_j..d_j]$, while insertions stay $\\le d_{\\max}+1$. So 'insertions $\\le(d_{\\max}+1)^m$' does not give $\\tilde O(n+d_{\\max}^m)$ with the merge as described; a different merge touching only new 1-positions (or another bound) is needed and not given. "
    "Second, independent gap for $m\\ge2$: in a flattened mixed-radix string, $L=S_{j-1}\\cap\\{y_k\\le d_j-p_j\\}$ is a prefix only for the most significant coordinate; otherwise it is a union of up to $(d_{\\max}+1)^{m-1}$ intervals, so per-job split/shift is not O(1) operations. The paper defers this entirely to [5]. "
    "Caveat: FW's merge is not reproduced in this manuscript; the finding assumes it is the mismatch-enumerating OR that their $2P+1$ count (l. 54) indicates."),
  "missing_hypothesis": None, "stated_elsewhere": None,
  "counterexample": "m=1, all d_j = D; one job each with p = D/2+1..D, then 10D jobs with p = D/2: insertions <= D+1, FW-style OR mismatches ~ 10D * D/2.",
  "checks": ["checks/C20_merge_mismatches.py"],
  "passes": {
    "restate": "Pm||sum p_j U_j (m constant) solvable in O~(n + d_max^m) by the trimmed DP on an m-dimensional dynamic string of size (d_max+1)^m.",
    "attack": "Cost model: per job O(1) split/concat + OR merge. Insertion bound (C19) true; merge cost = mismatches, not bounded by insertions (script). Multi-dim trimming is not a single split.",
    "proof_steps": "Lemma 4.1 (C19): OK. 'remains the same as in [5]' (l. 92): WRONG/GAP - FW's cost analysis needs |S+p| = |S| (mismatches = 2 x insertions), false after trimming; multi-dim extraction of L in O(1) ops: GAP.",
    "hypothesis_ledger": "m constant (l. 9) used for the Õ; sorted deadlines used in the DP. What is missing is a bound on merge cost, not a hypothesis.",
    "cross_statement": "Same defect applies to the single-machine main result C15 (l. 68) and C11 (l. 52); l. 54 compares 'insertions' d_max+1 with FW's 2P+1, which counts mismatches (insertions + deletions)."},
  "alternate_readings": ["Charitable reading: 'implemented in the same way as FW' means some OR procedure with cost O~(#new 1-positions). Then the bound follows, but no such procedure is described, and LCE comparison of the two strings visits old-only mismatches too."],
  "prover_hint": "unclear",
  "prover_note": "Running-time claim, not formalisable; Lemma 4.1 itself is provable; mismatch blow-up witnessed by checks/C20_merge_mismatches.py.",
  "new_claim_suggested": "Merge cost: sum_j |S~_j Δ S_{j-1}| (cost of FW-style OR) <= O~(n + d_max) - FALSE, witness checks/C20_merge_mismatches.py; attach to C15/C11."})
R.append(nd("C21", 0.8,
  "An O~(n+p_max) algorithm for 1||sum p_j U_j would give O~(n+w_max) for Subset Sum (a breakthrough); Chen-Lian-Mao-Zhang [4] give O~(n + sqrt(w t)) for Subset Sum.",
  "Reduction items w_i -> jobs p_i = w_i, d_i = t preserves p_max = w_max, so the implication holds. Best known Subset Sum bound in w_max is O~(n + w_max^{3/2}), so O~(n + w_max) would be new. The cited O~(n + sqrt(w_max t)) matches [4] as I know it; 'w' undefined (w_max intended).",
  "No proof; implication is the C01 reduction. OK.", "None.", "Consistent with C01 and C03.",
  "unclear", "Remark; only the reduction (p_max preserved) is formalisable.",
  alt=["'w' = w_max (maximum item weight); under this reading the citation is accurate."]))
for r in R:
    q = r["exact_quote"]
    if q is not None:
        assert q in paper, r["claim_id"]
json.dump({"reviews": R}, open(os.path.join(AUD, "audit", "adversary_C.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("ok", len(R))
