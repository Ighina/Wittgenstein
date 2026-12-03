import json
BF = "checks/C04_C14_dp_bruteforce.py"
MC = "checks/C14_merge_cost_vs_insertions.py"
bfout = ("`trials 4000 failures {'C04': 0, 'C05': 0, 'C06': 0, 'C07': 0, 'C08': 0, 'C12': 0, "
         "'C13': 0, 'C14': 0}`; `unsorted: new!=LM in 1062 of 3000; Lemma3.2 bound still held for new sets`")


def R(cid, conf, ev, passes, hint, note, alt=None, new=None, checks=(BF,)):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": ev, "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": list(checks), "passes": passes, "alternate_readings": alt or [],
            "prover_hint": hint, "prover_note": note, "new_claim_suggested": new}


sortnote = ("Sortedness $d_1\\le\\dots\\le d_n$ is supplied by the EDF paragraph (l. 19: jobs 'may be scheduled "
            "in the sorted order of their deadlines', and the constraint is written with index order $i\\le j$); "
            "assumptions.md records it as standing.")

revs = [
    R("C04", 0.9,
      "Standard Jackson/EDF exchange argument. Brute force over all subsets and all permutations of random "
      "instances ($n\\le6$, $p\\le5$, $d\\le12$, deadlines sorted): a subset is schedulable in some order iff the "
      "deadline-sorted prefix condition holds. " + bfout + " The quantifier 'for all $j \\in J$' should read $J^*$ (typo).",
      {"restate": "Jobs indexed by non-decreasing deadline. $J$ can be scheduled with all jobs early iff $\\forall j\\in J: \\sum_{i\\in J, i\\le j} p_i\\le d_j$.",
       "attack": "Exhaustive permutation check on 4000 random instances: 0 mismatches. Ties in deadlines harmless.",
       "proof_steps": "Cited [9]; exchange argument OK.",
       "hypothesis_ledger": sortnote,
       "cross_statement": "Used by C05; consistent."},
      "prove", "Exchange argument: swap adjacent deadline inversions in a feasible order; EDF order is then feasible.",
      alt=["'for all j in J' read as J* (intended): true. Literal J undefined; uncharitable reading only."]),
    R("C05", 0.88,
      "The DP equations (3a)-(3c) are not printed in the manuscript (extraction loss); reconstructed as $S_0=\\{0\\}$, "
      "$S_j=(S_{j-1}+\\{0,p_j\\})\\cap[0..d_j]$ (l. 25, 29). Brute force: $S_n$ equals the set of totals of "
      "EDF-feasible subsets on all 4000 instances. " + bfout,
      {"restate": "With sorted deadlines, $S_j=\\{\\sum_{i\\in J}p_i : J\\subseteq[j]$ EDF-feasible$\\}$; optimum $=\\max S_n$.",
       "attack": "p=0 jobs, d=0 deadlines, equal deadlines: all pass.",
       "proof_steps": "Not given (cited); standard induction on j OK.",
       "hypothesis_ledger": sortnote + " Induction needs sorted order: job j is last in EDF order among J subset of [j].",
       "cross_statement": "Consistent with C04, C08."},
      "prove", "Induction on j: x in S_j iff some feasible J subset of [j] has sum x; job j is last, so its constraint is x <= d_j."),
    R("C06", 0.92,
      "For the Lawler-Moore sets the invariant is immediate from the intersection with $[0..d_j]$. For the new "
      "algorithm's sets $S_j=\\tilde S_j\\cup S_{j-1}$ it needs $d_{j-1}\\le d_j$ (then $\\tilde S_j\\subseteq[p_j..d_j]$, "
      "$S_{j-1}\\subseteq[0..d_{j-1}]\\subseteq[0..d_j]$); without sorting the new sets can exceed $d_j$ "
      "(1062/3000 unsorted instances give new $\\ne$ LM). Sorted instances: 0 failures for both. " + bfout,
      {"restate": "$\\forall j\\ge1$: $S_j\\subseteq[0..d_j]$ ($S_0=\\{0\\}$).",
       "attack": "Unsorted deadlines break it for the new sets only; sortedness is standing.",
       "proof_steps": "'by construction' OK for LM; induction with sortedness for the new sets.",
       "hypothesis_ledger": sortnote,
       "cross_statement": "Used by C07/C08."},
      "prove", "Induction on j using d_{j-1} <= d_j and S~_j subset of [p_j..d_j]."),
    R("C07", 0.92,
      "Given $S_{j-1}\\subseteq[0..d_{j-1}]\\subseteq[0..d_j]$, $[0..d_j]=[0..d_j-p_j]\\sqcup(d_j-p_j..d_j]$ with integer "
      "(possibly negative) $d_j-p_j$. When $p_j>d_j$, $L=\\emptyset$, $R=S_{j-1}$. 'split $S_j$' is a typo for "
      "$S_{j-1}$ (definitions on the same line). " + bfout,
      {"restate": "$S_{j-1}=L_{j-1}\\sqcup R_{j-1}$.",
       "attack": "p_j>d_j, p_j=0 (R empty), d_j=0: all pass.",
       "proof_steps": "Interval partition OK.",
       "hypothesis_ledger": "Uses C06 and $d_{j-1}\\le d_j$ (standing).",
       "cross_statement": "Index typo S_j vs S_{j-1} harmless."},
      "prove", "Partition [0..d_j] at d_j - p_j (write y + p <= d to avoid truncated subtraction); omega.",
      alt=["Truncated natural subtraction d_j - p_j = 0 when p_j > d_j would put 0 into L and p_j > d_j into S~_j: wrong; the integer reading is intended."]),
    R("C08", 0.92,
      "$(S+\\{0,p\\})\\cap[0..d]=(S\\cap[0..d])\\cup((S\\cap[0..d-p])+p)$ and $S\\cap[0..d]=S$ by C06 + sorting. "
      "Brute force: new sets equal LM sets for every $j$ on 4000 sorted instances; differ on 1062/3000 unsorted "
      "ones, so sortedness is load-bearing but standing. " + bfout,
      {"restate": "$S'_0=\\{0\\}$, $S'_j=((S'_{j-1}\\cap[0..d_j-p_j])+p_j)\\cup S'_{j-1}$; with sorted $d$, $S'_j=S_j$.",
       "attack": "Unsorted counterexamples exist but are excluded by the standing EDF order.",
       "proof_steps": "Set identity OK; induction OK.",
       "hypothesis_ledger": sortnote,
       "cross_statement": "Consistent with C05-C07 and C16 ('sets are the same as in FW')."},
      "prove", "Induction on j with the set identity and C06; include a Monotone d hypothesis."),
    R("C12", 0.93,
      "New sets are monotone ($S_j\\supseteq S_{j-1}$ by definition), so if $x\\in\\tilde S_j\\setminus S_{j-1}$ then "
      "$x\\in S_k$ for all $k\\ge j$, hence $x\\notin\\tilde S_k\\setminus S_{k-1}$ for $k>j$. Holds even without sorted "
      "deadlines. Brute force 0 failures. " + bfout + " The display uses index $i$ in the set-builder but $j$ in the condition: typo.",
      {"restate": "$\\forall x$: $|\\{j\\in[n]: x\\in\\tilde S_j\\setminus S_{j-1}\\}|\\le1$.",
       "attack": "p_j=0 (no insertions), repeated identical jobs: pass.",
       "proof_steps": "Monotonicity OK; the 'filtered by d_j' remark is not needed for this step.",
       "hypothesis_ledger": "Nothing beyond the definition of the new update.",
       "cross_statement": "Consistent with C13/C14."},
      "prove", "S monotone in j; after the first insertion x stays in S_k, so it is never inserted again."),
    R("C13", 0.93,
      "Double counting is valid because every $\\tilde S_j\\subseteq[p_j..d_j]\\subseteq[0..d_{\\max}]$ (by construction of "
      "$L_{j-1}$, independent of sorting). Brute force: lhs = rhs on all instances. " + bfout,
      {"restate": "$\\sum_j|\\tilde S_j\\setminus S_{j-1}|=\\sum_{x\\in[0..d_{\\max}]}|\\{j: x\\in\\tilde S_j\\setminus S_{j-1}\\}|\\le d_{\\max}+1$.",
       "attack": "Elements outside [0..d_max] impossible since y + p_j <= d_j.",
       "proof_steps": "Sum swap OK; <= from C12 OK.",
       "hypothesis_ledger": "Needs S~_j subset of [0..d_max]: holds.",
       "cross_statement": "Index typo i/j only."},
      "prove", "Finset.sum_comm / card_eq_sum_ones over range (d_max+1), then C12."),
    R("C14", 0.9,
      "Lemma 3.2 as stated (number of insertions) is true for the new sets, with or without sorted deadlines (bound "
      "held on all sorted and unsorted random instances). " + bfout + "\n\n"
      "**Cross-statement note (not a defect of C14; for C11/C15):** Lemma 3.2 bounds only insertions. A "
      "mismatch/LCE-based OR merge of the *truncated* strings $x_{\\tilde S_j}$ and $x_{S_{j-1}}$ visits "
      "$|\\tilde S_j\\triangle S_{j-1}|=2|\\tilde S_j\\setminus S_{j-1}|+|R_{j-1}|$ positions (since "
      "$|\\tilde S_j|=|L_{j-1}|$), so the FW identity $|S\\triangle(S+p)|=2|(S+p)\\setminus S|$ is lost once the shifted "
      "string is trimmed to length $u$. `" + MC + "`: `n 2201 dmax 400 insertions 400 mismatches 800800 sum|R| 800000`; "
      "restricted to the window $[p_j..d_j]$: `window variant: n 2000 insertions 1 window mismatches 200002`, i.e. "
      "$\\Theta(n\\,d_{\\max})$ merge work against $O(d_{\\max})$ insertions. The manuscript does not say how FW's merge "
      "is charged; it only says it 'can be implemented in the same way as by Fischer and Wennmann'.",
      {"restate": "$\\sum_{j\\in[n]}|\\tilde S_j\\setminus S_{j-1}|\\le d_{\\max}+1$ (summation index printed as i).",
       "attack": "Random sorted and unsorted instances, p=0, d=0: bound holds.",
       "proof_steps": "C12 OK, C13 OK.",
       "hypothesis_ledger": "No sortedness needed for the bound.",
       "cross_statement": "Lemma 3.2 yields O~(n+d_max) only if the merge costs O~(insertions+1); for truncated strings mismatches also include |R_{j-1}|, not bounded by Lemma 3.2: gap in C11/C15."},
      "prove", "Combine C12 and C13: fibres over x in [0..d_max] each have size <= 1.",
      new={"label": "Merge cost of OR(x_{S~_j}, x_{S_{j-1}}) is O~(|S~_j \\ S_{j-1}| + 1)",
           "lines": [52, 68],
           "reason": "C15 needs it; trimming the shift loses |S Δ (S+p)| = 2|(S+p)\\S|; mismatches = 2*insertions + |R_{j-1}|, Theta(n*d_max) on a concrete instance (checks/C14_merge_cost_vs_insertions.py)."},
      checks=(BF, MC)),
]
json.dump({"reviews": revs}, open("audit/adversary_A.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok", len(revs))
