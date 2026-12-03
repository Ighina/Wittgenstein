import json, os
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEP = ("Conditional on Theorem 2 (C07): the stated running time is only as good as the O(n^{7/3}) randomized "
       "detector; C07 is reviewed separately and its BFS+ correctness argument (l. 101-122, detection rule only in a "
       "figure) is the load-bearing risk. Not flagged here because the defect, if any, lives in C07.")


def R(cid, conf, hint, note, restate, attack, steps, ledger, cross, evidence, checks=None, alt=None):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": evidence, "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": checks or [],
            "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                       "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": alt or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


rev = [
    R("C03", 0.95, "prove",
      "f(w)=2w/(w+1) is increasing (f'=2/(w+1)^2>0); f(2.372)=4.744/3.372=1.40688<1.407; norm_num.",
      "For omega < 2.372: 2*omega/(omega+1) <= 1.407, hence O(m^{2omega/(omega+1)}) is contained in O(m^{1.407}).",
      "Monotone in omega; boundary omega=2.372 gives 1.406880...; omega=2 gives 4/3. The older bound omega<2.3728596 "
      "would give 1.407031>1.407, but the paper uses 2.372 (l. 11), so the claim holds.",
      "single numeric step: OK",
      "omega<2.372 (l. 11) used at the boundary evaluation.",
      "Same 2omega/(omega+1)=1.407 reused at l. 218 (segment intersection graphs); consistent.",
      "Script output: `d/dw = 2/(w + 1)**2`; `593/250 1.4068801897983392 True`; "
      "`5932149/2500000 1.4070313510826244 False` (older bound, not used by the paper).",
      ["checks/C03_ayz_exponent.py"]),
    R("C04", 0.75, "unclear",
      "Cited complexity reduction; not formalisable without a machine model. Matches the n^2*T(n^{1/3}) shape of "
      "[39, Thm 6.3] as quoted at l. 162.",
      "If triangle detection on n-vertex graphs runs in O(n^3/f(n)) for a nondecreasing f, then n x n BMM runs in "
      "O(n^3/f(n^{1/3})).",
      "Consistency against the paper's own quotation of [39, Thm 6.3] (l. 162): n^2*T(n^{1/3}) with T(n)=n^3/f(n) "
      "gives n^3/f(n^{1/3}). The standard VW-W block reduction ((n^{2/3})^3 = n^2 detector calls on ~n^{1/3} "
      "vertices plus <= n^2 repeated finds after edge removal) has exactly this shape.",
      "cited, no proof: N/A",
      "Theorem 1 is about (deterministic) algorithms; the paper applies it to a randomized detector (C05, C29). "
      "Amplifying error over ~n^2 calls costs O(log n), which the paper accounts for with O-tilde (l. 33) and the "
      "explicit log n of Theorem 3.",
      "Theorem 1 (no log factor) vs [39, Thm 6.3] as quoted at l. 162 (randomized, log n): differ only by the "
      "randomization/log factor; no contradiction.",
      "Citation-level check from the manuscript only; [39]/[2] not available. No internal inconsistency found."),
    R("C05", 0.7, "prove",
      "Exponent arithmetic: f(n)=n^{2/3}, 3-(2/3)(1/3)=25/9; norm_num. Whole claim conditional on C07.",
      "Theorem 2 gives triangle detection in O(n^{7/3}) = O(n^3/f(n)) with f(n)=n^{2/3}; Theorem 1 then gives BMM in "
      "O~(n^{3-2/9}) = O~(n^{25/9}).",
      "f(n)=n^{2/3} is nondecreasing (Theorem 1 hypothesis holds). Exponent 3-(2/3)/3=25/9 verified exactly. O-tilde "
      "absorbs the log n from amplifying the randomized detector over ~n^2 calls. " + DEP,
      "choice of f: OK; exponent: OK; randomized use of Theorem 1: GAP, filled by log n amplification (explicit in "
      "Thm 3 proof, l. 162).",
      "Uses Theorem 1's nondecreasing-f hypothesis (holds) and Theorem 2's bound (C07).",
      "Consistent with Theorem 3 (O(n^{25/9} log n)) and C30.",
      "Script: `C05 BMM exponent: 25/9 ==25/9: True`.",
      ["checks/C05_C30_C06_exponents.py"]),
    R("C06", 0.6, "prove",
      "Saving exponent: 2k/9 for k=3l, (2k-2)/9 for k=3l+1, (2k-4)/9 for k=3l+2; positive for all k>=3. "
      "Conditional on C07/C32.",
      "Theorem 4's k-clique runtimes beat n^k by a polynomial factor n^{2k/9}, contradicting the combinatorial "
      "k-clique conjecture (no combinatorial O(n^{k-delta}) algorithm for any k>=3).",
      "Exact check k=3..12: the saving is exactly 2k/9 only for k divisible by 3; for k=3l+1 it is (2k-2)/9 and for "
      "k=3l+2 it is (2k-4)/9 (k=4: 2/3 not 8/9; k=5: 2/3 not 10/9). So the literal factor n^(2k/9) at l. 36 holds "
      "only for k=3l, which Theorem 4 (l. 182) itself makes explicit. The refutation survives for every k>=3 since "
      "every saving is positive (min 2/3). Treated as an imprecise introductory summary under the charitable reading "
      "k=3l, not a finding. " + DEP,
      "arithmetic from Theorem 4: OK for k=3l; overstated factor for k not divisible by 3 (minor wording; Theorem 4 "
      "gives the correct bounds).",
      "Relies on Theorem 4 (C32), hence Theorem 2 (C07), and on the Nesetril-Poljak reduction staying combinatorial "
      "(auxiliary graph built in O(n^{2l}) <= O(n^{7l/3})).",
      "l. 36 'n^(2k/9)' vs Theorem 4 (l. 182) residue-dependent bounds: consistent only for k=3l. Theorem 4's own "
      "exponents verified (k=100 -> 78, matching l. 180).",
      "Script: `4 ... saving 2/3 claimed 2k/9 8/9 SMALLER`; `6 ... saving 4/3 claimed 2k/9 4/3 ok`; "
      "`k=100 runtime exp 78`.",
      ["checks/C05_C30_C06_exponents.py"],
      ["Reading A: factor n^{2k/9} for every k>=3 -- false for k not divisible by 3 (saving is (2k-2)/9 or (2k-4)/9).",
       "Reading B: factor n^{2k/9} for k=3l, the case Theorem 4 leads with -- true. The conjecture is refuted for "
       "every k under both readings (conditional on C07)."]),
    R("C29", 0.55, "unclear",
      "Rests on cited [39, Thm 6.3] plus C07; only the exponent 2+beta/3=25/9 is formalisable (see C30).",
      "There is a randomized combinatorial algorithm computing the n x n Boolean product whp in O(n^{25/9} log n) "
      "time (and a witness matrix).",
      "beta=7/3 lies in the required range 2<=beta<=3; exponent 25/9 checked (C30). " + DEP,
      "Apply [39, Thm 6.3] with beta=7/3: OK as arithmetic. 'using O(nm^(-1/3) log n) random trials': GAP -- [39, "
      "Thm 6.3] as quoted (l. 162) takes a T(n)=O(n^beta) detector and already outputs O(n^{2+beta/3} log n). If "
      "that log n is the reduction's own overhead, a detector amplified to per-call error 1/poly(n) costs "
      "N^{7/3} log n per call on N~n^{1/3} vertices and the naive total is n^{25/9} log^2 n. The paper does not say "
      "whether the two log factors coincide (they do if the log n in Thm 6.3 is exactly the detector amplification). "
      "Cannot settle without [39]; not a concrete defect.",
      "Hypothesis 2<=beta<=3: holds. Implicit: [39, Thm 6.3] must accept a randomized detector whose per-call error "
      "is driven below the union-bound budget; the amplification sentence addresses this.",
      "Consistent with C05 (O-tilde n^{25/9}) and C30; witness clause handled in C31.",
      "Arithmetic only, via C30 script.",
      ["checks/C05_C30_C06_exponents.py"]),
    R("C30", 0.98, "prove", "2 + (7/3)/3 = 25/9; norm_num.",
      "2 + beta/3 with beta = 7/3 equals 25/9.",
      "Exact rational arithmetic.",
      "single step: OK",
      "beta in [2,3]: 7/3 in range.",
      "Matches Theorem 3 and l. 33.",
      "Script: `C30: 25/9 True`.",
      ["checks/C05_C30_C06_exponents.py"]),
    R("C31", 0.7, "unclear",
      "Algorithmic claim; find-triangle/record-k/delete-edge loop gives valid witnesses; completeness only whp "
      "because the detector is randomized.",
      "Running the [39] BMM-to-triangle-detection loop (find triangle (i,j,k) in tripartite (I,J,K), set w_ij=k, "
      "delete edge ij, repeat) with the new detector yields a Boolean product witness matrix.",
      "A triangle in a tripartite graph has one vertex per part, so k with a_ik=b_kj=1 is a genuine witness; deleting "
      "ij bounds the number of finds by n^2. 'Ensures a witness is found for each pair' holds only whp since the "
      "detector can miss a triangle; Theorem 3 is already 'with high probability', so consistent. TD-1 returns an "
      "explicit triangle (l. 96), including the different triangle of Case 2.2 -- still a valid witness. " + DEP,
      "witness validity: OK; termination: OK; completeness: OK whp ('ensures' should read 'whp').",
      "Uses that the detector outputs a triangle, not just a bit: TD-1 does (l. 96).",
      "Consistent with the bracketed clause of Theorem 3 and footnote 2.",
      "No computation applicable."),
    R("C46", 0.65, "unclear",
      "Cited equivalence [39, Thm 6.1]; delta must be <= 0.01 for listing n^{2.99} triangles, allowed by 'some "
      "constant delta>0'.",
      "Via [39, Thm 6.1], listing up to n^{2.99} triangles and verifying a Boolean product each admit randomized "
      "combinatorial O(n^{3-delta}) algorithms.",
      "Listing n^{2.99} triangles needs Omega(n^{2.99}) output time, so delta<=0.01 -- compatible with 'some "
      "constant'. Product verification follows directly from Theorem 3. The [39] equivalences are stated for "
      "deterministic combinatorial algorithms; with a randomized detector the reductions need error amplification "
      "over poly(n) calls (log factor), absorbed in n^{3-delta}. " + DEP,
      "cited, no proof: N/A; verification via Theorem 3: OK; listing via [39]: OK modulo citation and randomization.",
      "Implicit: [39]'s reductions tolerate a randomized detector with amplified error.",
      "Consistent with the citations of [39, Thm 6.1] at l. 29 and l. 152.",
      "No computation applicable."),
]
out = os.path.join(A, "audit", "adversary_adv4.json")
with open(out, "w", encoding="utf8") as fh:
    json.dump({"reviews": rev}, fh, ensure_ascii=False, indent=1)
print("wrote", out, len(rev))
