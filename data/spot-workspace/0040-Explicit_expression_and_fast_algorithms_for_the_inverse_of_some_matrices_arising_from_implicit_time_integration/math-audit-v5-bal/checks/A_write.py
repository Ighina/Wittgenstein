import json, sys
A = sys.argv[1]
paper = open(A + '/../paper.md', encoding='utf8').read()
chk = ["checks/A_C01_C07_symbolic.py"]


def nd(cid, conf, restate, attack, steps, ledger, cross, note, alt, extra):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False,
            "confidence": conf, "severity": None, "category": None,
            "defect_location": None, "exact_quote": None, "evidence": extra,
            "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": chk,
            "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                       "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": alt, "prover_hint": "prove", "prover_note": note,
            "new_claim_suggested": None}


sig_alt = ["Literal verbal definition (l. 87 / l. 147): sigma_{n+1-k} = e_k (products of k "
           "arguments). Under it the displayed formula is false (n=1: constant coefficient would be "
           "e_0=1 instead of c0*c1). Charitable reading sigma_m = e_m (subscript = degree): formula "
           "correct. The verbal sentence is a notational slip repeated in Lemma 2.1; not counted as a "
           "finding (note for formaliser: use Multiset.esymm with the subscript as degree)."]

q06 = "\\prod_{\\substack{k=0 \\\\ k\\ne j}}^{n} (c_j - c_k), & i\\ne j,"
assert q06 in paper, "quote missing"

rev = [
    nd("C01", 0.93,
       "For c_0..c_n, prod_k (x-c_k) = sum_{k=0}^{n+1} (-1)^{n+1-k} e_{n+1-k}(c) x^k.",
       "Exact sympy expansion for n=1..4: identity holds; k=n+1 gives e_0=1.",
       "No proof; Vieta (OK).", "No hypotheses needed (distinctness unused, harmless).",
       "Verbal sigma definition at l. 87 conflicts with the subscript convention; (2.2) is correct "
       "only under sigma_m=e_m, which (2.3) and (2.5) also need.",
       "Vieta: Multiset.prod_X_sub_C_coeff / esymm.", sig_alt,
       "Script: `symbolic n=1..4: {'C01': True, ...}`."),
    nd("C02", 0.93,
       "V_{kj}=c_j^k. For distinct c, (V^{-1})_{ij} = (-1)^{n-j} e_{n-j}(c without c_i)/prod_{l!=i}(c_i-c_l).",
       "Row i of V^{-1} is the coefficient vector of the Lagrange polynomial psi_i/psi_i(c_i); the "
       "x^j coefficient of psi_i is (-1)^{n-j} e_{n-j}(rest). Exact check Vi*V = I on 30 random "
       "rational instances, n=1..5.",
       "Cited (Traub); correct.", "Distinctness makes denominators nonzero.",
       "Orientation matches V (l. 20-24) and its use in Thm 2.2 (W = V^{-1}(HV)).",
       "Show M*V = 1 for the stated M (Lagrange/Vieta), hence V^{-1} = M.", sig_alt,
       "Script: `C02 (2.3) Vi*V==I on 30 random exact instances: True`."),
    nd("C03", 0.93,
       "psi_i(x)=prod_{k!=i}(x-c_k)=sum_{k=0}^n (-1)^{n-k} e_{n-k}(c without c_i) x^k.",
       "Symbolic check n=1..4, all i: holds.", "Vieta, OK.", "None needed.",
       "Same sigma convention issue as C01.", "Vieta on n roots.", sig_alt,
       "Script: `'C03': True`."),
    nd("C04", 0.95,
       "psi_i'(x)=sum_{m!=i} prod_{k!=i,m}(x-c_k).",
       "Symbolic check n=1..4, all i: holds.", "Product rule, OK.", "None.",
       "Consistent with (2.7).", "Polynomial.derivative_prod over univ.erase i.", [],
       "Script: `'C04': True`."),
    nd("C05", 0.93,
       "Termwise derivative of (2.5) gives (2.6); equating with (2.4) gives polynomial identity (2.7).",
       "k=0 term has factor k=0, so the x^{-1} is harmless. Symbolic check n=1..4: holds.",
       "(2.6) OK; (2.7) OK.", "None.", "Uses C03, C04 consistently.",
       "Polynomial identity; in Lean sum from k=1 or use derivative of the coefficient form.",
       ["Literal k=0 term 0*x^{-1} undefined at x=0; charitable reading: term is 0. Harmless."],
       "Script: `'C05': True`."),
    {"claim_id": "C06", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.9,
     "severity": "minor", "category": "Counterexample",
     "defect_location": "Lemma 2.1 statement, case i != j (l. 127)",
     "exact_quote": q06,
     "evidence": (
         "The left side of Lemma 2.1 is $\\psi_i'(c_j)$. For $i\\ne j$, every term $m\\ne j$ of (2.4) "
         "at $x=c_j$ contains the factor $c_j-c_j=0$, so $\\psi_i'(c_j)=\\prod_{k\\ne i,j}(c_j-c_k)$ "
         "-- exactly what the proof derives (l. 191). The statement prints $\\prod_{k\\ne j}(c_j-c_k)$, "
         "which carries the extra factor $(c_j-c_i)\\ne0$. Witness $n=1$, $c=(0,2)$, $i=0,j=1$: "
         "LHS $=1\\cdot c_1^0\\sigma_0=1$, stated RHS $=c_1-c_0=2$. Script output: "
         "`C06 witness n=1 c=(0,2), i=0,j=1: LHS= 1  stated RHS= 2  proof RHS= 1`; random exact "
         "instances n=1..5: `mismatches 627 matches 41 (matches only when c_j-c_i=1)`. "
         "Theorem 2.2's off-diagonal entry $\\frac{1}{c_j-c_i}\\prod_{k\\ne j}(c_j-c_k)/\\prod_{k\\ne i}(c_i-c_k)$ "
         "agrees with the proof's version, not with the printed lemma (which would drop the "
         "$1/(c_j-c_i)$ factor). The defect is confined to the lemma statement; the proof's "
         "'Which completes the proof' does not establish the statement as printed."),
     "missing_hypothesis": None, "stated_elsewhere": None,
     "counterexample": "n=1, c_0=0, c_1=2, i=0, j=1: LHS = 1, stated RHS = 2.",
     "checks": chk,
     "passes": {
         "restate": "For distinct c, 0<=i,j<=n: sum_k (-1)^{n-k} k c_j^{k-1} e_{n-k}(c without c_i) "
                    "= prod_{k!=j}(c_j-c_k) if i!=j; = sum_{m!=i} prod_{k!=i,m}(c_j-c_k) if i=j.",
         "attack": "n=1, c=(0,2), i=0, j=1 breaks case i!=j; case i=j holds (random exact check).",
         "proof_steps": "(2.4) OK; (2.5)/(2.6) OK; (2.7) OK; evaluation at c_j OK, yields "
                        "prod_{k!=i,j}; conclusion 'completes the proof' WRONG for i!=j (proved "
                        "formula differs from stated one).",
         "hypothesis_ledger": "Distinctness irrelevant: printed i!=j case fails for every distinct c "
                              "with c_j-c_i != 1.",
         "cross_statement": "Thm 2.2 (l. 236, 264) matches the proof version, so Thm 2.2 is "
                            "unaffected; the lemma as cited is misstated."},
     "alternate_readings": ["Typo for k != i,j: under that reading the lemma is true (= C07). "
                            "Under the printed text it is false."],
     "prover_hint": "refute",
     "prover_note": "Refute with n=1, c=![0,2], i=0, j=1 (LHS=1, RHS=2); corrected form "
                    "prod_{k!=i,j} provable via psi_i'(c_j).",
     "new_claim_suggested": None},
    nd("C07", 0.93,
       "For i!=j: sum_{m!=i} prod_{k!=i,m}(c_j-c_k) = prod_{k!=i,j}(c_j-c_k); for i=j unchanged.",
       "Each term m not in {i,j} contains factor (c_j-c_j)=0; only m=j survives. Random exact "
       "check n=1..5, all i,j: Lemma LHS equals this RHS.",
       "Single step, OK.", "None needed.",
       "Disagrees with the printed Lemma 2.1 (C06) for i!=j; agrees with Thm 2.2.",
       "Finset.sum_eq_single j; other terms have the k=j zero factor.", [],
       "Script: `C07 proof version holds on all random instances: True`."),
]
json.dump({"reviews": rev}, open(A + '/audit/adversary_A.json', 'w', encoding='utf8'),
          indent=1, ensure_ascii=False)
print('written', len(rev))
