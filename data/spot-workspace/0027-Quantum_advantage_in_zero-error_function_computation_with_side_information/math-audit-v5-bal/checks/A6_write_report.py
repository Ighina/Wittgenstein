import json, sys
AUD = r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0027-Quantum_advantage_in_zero-error_function_computation_with_side_information\math-audit-v5-bal"
paper = open(AUD + r"\..\paper.md", encoding="utf-8").read()
LP = sys.argv[1] if len(sys.argv) > 1 else "LP search over Z5^2-circulant rank-5 Gram matrices: not completed."

R = []
R.append({
 "claim_id": "C38", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.9,
 "severity": "minor", "category": "Invalid inference",
 "defect_location": "proof of Claim 3: eq. (6) (l. 254-256) versus l. 274, and the chain at l. 293 (with the quoted Theorem 1 of [21], l. 246)",
 "exact_quote": "H_{5}^{2}(4) \\subseteq C_{5} \\vee C_{5}.",
 "evidence": (
  "**(i) Eq. (6) is false and contradicts the line that 'proves' it.** L. 274 shows $E(C_5\\vee C_5)\\subseteq E(H_5^2(4))$, i.e. $C_5\\vee C_5\\subseteq H_5^2(4)$, and then concludes (6) $H_5^2(4)\\subseteq C_5\\vee C_5$, which is the reverse inclusion. Computed (checks/A6_c5_products.py): $|E(C_5\\boxtimes C_5)|=100$, $|E(C_5\\vee C_5)|=200$, $|E(H_5^2(4))|=250$; `E(OR) subset E(H): True`, `E(H) subset E(OR): False`, witness $(0,0)\\sim(2,2)$ in $H$ (difference $(2,2)$, sum $4$), not adjacent in $C_5\\vee C_5$.\n\n"
  "**(ii) With the true inclusion, Prop. 6 gives the wrong direction.** In the paper's convention (Def. 4: non-adjacent vertices orthogonal; Prop. 6: $G\\subseteq H\\Rightarrow\\xi(H)\\le\\xi(G)$), $C_5\\vee C_5\\subseteq H$ gives $\\xi(H)\\le\\xi(C_5\\vee C_5)$, not the first inequality of l. 293. In fact that inequality is false in the paper's convention: $\\overline{H}$ is the Cartesian product $C_5\\square C_5$ (differences $\\pm2$ in one coordinate), $\\chi(\\overline H)=3$, and $e_{\\mathrm{colour}(v)}$ is a valid paper-convention representation of $H$ in $\\mathbb C^3$ (script output: `paper-convention orth. rep. of H in dim 3 valid: True`). So $\\xi(H)\\le 3<5=\\vartheta(C_5)^2=\\vartheta(C_5\\vee C_5)\\le\\xi(C_5\\vee C_5)$ by Lemma 2 and Lemma 3.\n\n"
  "**(iii) The quoted result of [21] does not fit the paper's definitions.** By l. 276, $C_5=Cay(\\mathbb Z_5,\\{x\\ge4\\})=H_5^1(4)$, and $d=4$ is divisible by $\\ell-1=4$, so the theorem quoted at l. 246 would give $\\xi_{sym}(C_5)=5^{1-1}=1$. That contradicts $\\xi_{sym}(C_5)\\ge\\xi(C_5)\\ge\\vartheta(C_5)=\\sqrt5$ (eq. (4), Lemma 3). In the standard convention (adjacent vertices orthogonal), $\\xi(H_5^2(4))\\ge\\omega(H_5^2(4))=10$ (explicit 10-clique in the script), so $\\xi_{sym}(H_5^2(4))=5$ fails there too. The paper's $H_\\ell^n(d)$ or its restatement of [21] is therefore not what [21] proves, and the value 5 cannot be imported as stated.\n\n"
  "**The statement survives.** In the paper's convention, $\\xi(C_5\\vee C_5)\\le\\chi(\\overline{C_5\\vee C_5})=\\chi(\\overline{C_5}\\boxtimes\\overline{C_5})=\\chi(C_5\\boxtimes C_5)=5$ (proper colouring $(i,j)\\mapsto i+2j$, verified). The lower bound $\\ge5$ comes from $\\vartheta$. So Claim 3 holds with equality, but the written proof is invalid.\n\n"
  "**Operational reading.** The quantum rate of $g$ needs states orthogonal on *adjacent* pairs of $C_5^{\\vee 2}$, i.e. $\\xi_{std}(C_5^{\\vee2})=\\xi_{paper}(C_5^{\\boxtimes2})$. That is a different quantity, and the trivial colouring argument does not bound it by 5. Numerical search (checks/A6_xi_C5strong2_search.py, 30 L-BFGS restarts) found no such representation in $d=5$ (residual 7.11), $6$ (3.30) or $7$ (1.15), but did find one in $d=9$ (1.2e-4). This is local optimisation and so inconclusive. " + LP),
 "missing_hypothesis": None, "stated_elsewhere": None,
 "counterexample": "Edge (0,0)-(2,2) of H_5^2(4) is not an edge of C5 v C5, so (6) fails. Also xi_paper(H_5^2(4)) <= 3 < 5 <= xi_paper(C5 v C5), so the first inequality of l. 293 fails.",
 "checks": ["checks/A6_c5_products.py", "checks/A6_xi_C5strong2_search.py", "checks/A6_sym_rep_C5or2.py"],
 "passes": {
  "restate": "Paper convention (Def. 4): min d such that there are unit vectors in C^d with non-adjacent vertices of C5 v C5 orthogonal; claim: this d is <= 5.",
  "attack": "Literal statement true: xi <= chi(complement) = chi(C5 x C5) = 5, and >= theta = 5.",
  "proof_steps": "C5=Cay OK; C5vC5=Cay(T) OK; E(C5vC5) subset E(H) OK; '(6) H subset C5vC5' WRONG (reversed); xi(C5vC5)<=xi(H) WRONG in paper convention (xi(H)<=3); xi<=xi_sym OK (eq. 4); xi_sym(H)=5 via [21] WRONG/misquoted (gives xi_sym(C5)=1; omega(H)=10)",
  "hypothesis_ledger": "No hypotheses. The proof silently switches to the [21] convention (adjacent orthogonal), which contradicts Def. 4 and Prop. 6.",
  "cross_statement": "Inconsistent with Def. 4/Prop. 6 (convention), with l. 274 (inclusion direction) and with C39/Lemma 3 (quoted [21] formula gives xi_sym(C5)=1)."},
 "alternate_readings": [
  "Paper convention xi: claim true (=5), proof invalid as shown.",
  "Standard convention xi (adjacent orthogonal): the proof's chain is valid with the correct inclusion C5vC5 subset H, but the quoted xi_sym(H_5^2(4))=5 is impossible for H as defined (omega(H)=10). The truth of the claim under this reading is open here."],
 "prover_hint": "prove",
 "prover_note": "Paper convention: exhibit the 5-dim representation phi(i,j)=e_{(i+2j) mod 5}. Non-adjacent pairs in C5 v C5 are adjacent in C5bar x C5bar and get different colours; lower bound not needed.",
 "new_claim_suggested": "Eq. (6) H_5^2(4) subseteq C5 v C5 (false; refute with edge (0,0)-(2,2))."})

R.append({
 "claim_id": "C39", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.9,
 "severity": None, "category": None, "defect_location": None, "exact_quote": None,
 "evidence": ("In the paper's convention, $\\xi(\\overline{C_5})$ needs adjacent vertices of $C_5$ to be orthogonal, i.e. the standard orthogonal rank of $C_5$. "
  "Upper bound: $\\le\\chi(C_5)=3$ (colour classes to basis vectors). Lower bound: in $\\mathbb C^2$ the vectors orthogonal to a given $v$ form the single line $v^\\perp$, so along an odd cycle the lines alternate between $\\ell$ and $\\ell^\\perp$, which is impossible. Hence $\\xi=3$. "
  "Since $C_5$ is self-complementary, $\\xi(\\overline{C_5})=\\xi(C_5)$, so the claim holds under either convention. "
  "Note: Prop. 8 as printed ($\\xi(G)\\le\\chi(G)$) is false in the paper's own convention: the edgeless $\\overline{K_2}$ has $\\xi=2>\\chi=1$. The correct form is $\\xi(G)\\le\\chi(\\overline G)$, which is the form C39 uses."),
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
 "passes": {"restate": "xi_paper(C5bar) = chi(C5) = 3.", "attack": "dim 2 ruled out by the odd-cycle argument; dim 3 by colouring.",
  "proof_steps": "No proof in this copy (App. F).", "hypothesis_ledger": "none",
  "cross_statement": "Prop. 8 misstated in the paper's convention (edgeless K2 counterexample); C39 uses the correct complement form."},
 "alternate_readings": ["Either convention gives 3 by self-complementarity."],
 "prover_hint": "prove", "prover_note": "Upper bound: colouring to basis vectors in C^3. Lower bound: in C^2 orthogonality is an involution on lines, which fails on an odd cycle.",
 "new_claim_suggested": None})

R.append({
 "claim_id": "C40", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.93,
 "severity": None, "category": None, "defect_location": None, "exact_quote": None,
 "evidence": ("The proof (l. 529) gives $\\alpha(C_5^{\\vee m})=\\alpha(C_5)^m=2^m$ (Prop. 3 by induction; its proof at l. 376-381 is correct) and $\\chi\\ge|V|/\\alpha=(5/2)^m$. "
  "Checked for $m=2$: `alpha(C5 v C5) = 4`, so $\\chi\\ge 25/4=6.25=(5/2)^2$. "
  "Using Prop. 3 for $m$-fold products needs the $m$-fold $\\vee$ to be associative, which is standard."),
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/A6_c5_products.py"],
 "passes": {"restate": "For all m>=1, chi(C5^{vm}) >= (5/2)^m.", "attack": "m=1: 3>=2.5; m=2: alpha=4 computed.",
  "proof_steps": "alpha multiplicative on OR products OK; alpha*chi>=|V| OK", "hypothesis_ledger": "none",
  "cross_statement": "Consistent with Prop. 3."},
 "alternate_readings": [], "prover_hint": "prove",
 "prover_note": "Show alpha(C5^{vm}) <= 2^m (projections of an independent set are independent), then pigeonhole over colour classes.",
 "new_claim_suggested": None})

R.append({
 "claim_id": "C41", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.88,
 "severity": None, "category": None, "defect_location": None, "exact_quote": None,
 "evidence": ("This uses Lemma 3 ($\\vartheta\\le\\xi$, with non-adjacent vertices orthogonal, which is the right convention for $\\vartheta$), Theorem 3 / Lemma 2 (multiplicativity of $\\vartheta$ on $\\boxtimes$, Lovász) and $\\vartheta(C_5)=\\sqrt5$. All are standard and correct in the paper's convention. "
  "Caveat for C42: the lower bound is stated for $\\xi(C_5^{\\boxtimes m})$, and it is transferred to $\\xi(C_5^{\\vee m})$ only through the false identification at l. 302."),
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
 "passes": {"restate": "xi_paper(C5^{xm}) >= theta(C5^{xm}) = theta(C5)^m = 5^{m/2}.", "attack": "m=1: xi(C5)=3 >= 2.236; m=2: 5 >= 5.",
  "proof_steps": "Lemma 3 OK; multiplicativity OK; theta(C5)=sqrt5 OK", "hypothesis_ledger": "none",
  "cross_statement": "Convention consistent with Def. 4/5."},
 "alternate_readings": [], "prover_hint": "unclear", "prover_note": "Needs the Lovász theta function, which is not in Mathlib; keep informal.",
 "new_claim_suggested": None})

R.append({
 "claim_id": "C42", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.88,
 "severity": "minor", "category": "Invalid inference",
 "defect_location": "proof of (2), 'Proof of R_quantum(g)' paragraph (l. 302), which C42 combines with (3) at l. 296",
 "exact_quote": "We have \\( C_{5}^{\\vee m} = \\overline{C_{5}^{\\boxtimes m}} = C_{5}^{\\boxtimes m} \\), and in particular \\( C_{5}^{\\vee 2} = C_{5}^{\\boxtimes 2} \\)",
 "evidence": ("$C_5^{\\vee2}\\ne C_5^{\\boxtimes2}$, and the two graphs are not even isomorphic: they have 200 and 100 edges (script: `C5vC5 isomorphic to C5xC5: False`). What is true is $C_5^{\\vee m}\\cong\\overline{C_5^{\\boxtimes m}}$ (script: `isomorphic to complement(C5xC5): True`). "
  "The derivation needs $\\xi(C_5^{\\vee m})=\\xi(C_5^{\\boxtimes m})$ twice: (a) to turn Claim 3, which bounds $\\xi(C_5^{\\vee2})$, into a bound on $\\xi(C_5^{\\boxtimes2})$ in (2); and (b) to turn (3), a lower bound on $\\xi(C_5^{\\boxtimes m})$, into one on $\\xi(C_5^{\\vee m})$. "
  "In the paper's convention Prop. 6 gives only $\\xi(C_5^{\\vee m})\\le\\xi(C_5^{\\boxtimes m})$. So step (a) does not follow, and the equality is justified only by a false graph identity. "
  "The statement itself is true in the paper's convention by another route: lower bound from Theorem 3 ($\\vartheta(G^{\\vee m})=\\vartheta(G)^m\\le\\xi(G^{\\vee m})$); upper bound from Prop. 7 applied to $\\vee$ factors, $\\xi(C_5^{\\vee m})\\le\\xi(C_5^{\\vee2})^{\\lfloor m/2\\rfloor}\\xi(C_5)^{m\\bmod 2}$, with $\\xi(C_5^{\\vee2})\\le5$ (C38) and $\\xi(C_5)=3$. The numerics $5^{m/2}\\le3\\cdot5^{(m-1)/2}$ hold for every $m$ (checked for m = 1..8; ratio $\\sqrt5/3<1$). "
  "Also, the odd case of (2) writes $\\chi(C_5^{\\boxtimes2})$ where $\\xi$ is meant. This is harmless because $\\chi(C_5^{\\boxtimes2})=5$ (colouring $i+2j$ verified)."),
 "missing_hypothesis": None, "stated_elsewhere": None,
 "counterexample": "C5 v C5 has 200 edges and C5 x C5 has 100, so C5^{v2} != C5^{x2}.",
 "checks": ["checks/A6_c5_products.py"],
 "passes": {"restate": "For m>=1: 5^{m/2} <= xi_paper(C5^{vm}) <= 3*5^{(m-1)/2}.",
  "attack": "m=1: sqrt5 <= 3 <= 3; m=2: 5 <= 5 <= 6.7; numerics hold for all m.",
  "proof_steps": "C5^{vm} = complement(C5^{xm}) OK up to isomorphism; '= C5^{xm}' WRONG; submultiplicativity OK; Claim 3 transfer to the strong product GAP/WRONG; combining with (3) relies on the WRONG equality",
  "hypothesis_ledger": "Uses C5 self-complementary (true).",
  "cross_statement": "The equality also sits behind l. 228 ('xi(C5^{vm}) = xi(C5^{xm})'). The operationally relevant quantity for g (Lemma 4: complement of G^{(m)}) is xi_paper(C5^{xm}); the paper's Theorem 4 literally uses xi(G^{(m)}). That is a convention clash between Lemma 4 and Theorem 4."},
 "alternate_readings": ["If xi means the standard rank (adjacent orthogonal), the lower bound still holds, but the upper bound needs xi_std(C5^{v2}) <= 5, which C38's proof does not establish (see C38)."],
 "prover_hint": "prove",
 "prover_note": "Paper convention: tensor the 5-dim colouring representation of C5^{v2} with the 3-dim umbrella; lower bound via theta (informal).",
 "new_claim_suggested": "l. 302 graph identity C5^{vm} = C5^{xm} (false for m>=2; refute by edge count)."})

R.append({
 "claim_id": "C43", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.9,
 "severity": None, "category": None, "defect_location": None, "exact_quote": None,
 "evidence": ("Definition 2 with $G^{(m)}=C_5^{\\vee m}$ (Theorem 1(b) for Table II). By Claim 1, every term $(1/m)\\log_2\\chi\\ge\\log_2(5/2)$, so the infimum is too. "
  "Minor reference slip: l. 226 says 'From Table I'; $g$ is Table II. Table II is an image, so the C2-only non-adjacency of $g$ cannot be checked from the text."),
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
 "passes": {"restate": "inf_m (1/m) log2 chi(C5^{vm}) >= log2(5/2).", "attack": "termwise bound", "proof_steps": "OK",
  "hypothesis_ledger": "relies on G_g^{(m)} = C5^{vm} (Theorem 1b, Table II)", "cross_statement": "Table I/II mislabel at l. 226 (typo)."},
 "alternate_readings": [], "prover_hint": "prove", "prover_note": "Monotonicity of log plus the termwise bound from C40; an inf of terms each >= c is >= c.",
 "new_claim_suggested": None})

R.append({
 "claim_id": "C44", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.6,
 "severity": None, "category": None, "defect_location": None, "exact_quote": None,
 "evidence": ("Numerics: $\\tfrac12\\log_2 5=1.16096<\\log_2(5/2)=1.32193$. Given the sandwich C42, $\\inf_m(1/m)\\log_2\\xi=\\tfrac12\\log_2 5$: it is attained at even $m$ ($5^{m/2}$ at both ends), and the odd terms decrease to it. "
  "The classical side follows from C43. "
  "Inherited problems: the proof chain uses the defective C38 proof (false eq. (6), a misquoted [21]) and the false identity at l. 302 (C42). "
  "There is also a convention issue. Lemma 4 makes the operational quantity $\\xi$ of the complement of $G^{(m)}$, i.e. orthogonality on adjacent pairs of $C_5^{\\vee m}$, which is $\\xi_{paper}(C_5^{\\boxtimes m})$. Theorem 4 as printed uses $\\xi(G^{(m)})=\\xi_{paper}(C_5^{\\vee m})$. Under Theorem 4's literal formula the value $\\tfrac12\\log_25$ is rigorously established by the corrected route in C42. Under Lemma 4's operational reading the upper bound needs $\\xi_{paper}(C_5^{\\boxtimes2})\\le5$, which the paper's argument does not establish (see C38; numerical search inconclusive). "
  "No specific counterexample, so not flagged; confidence reduced."),
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/A6_c5_products.py", "checks/A6_xi_C5strong2_search.py"],
 "passes": {"restate": "R_q(g) = 1/2 log2 5 < log2(5/2) <= R_c(g).", "attack": "numeric inequality true; limit of odd-m upper bounds = 1/2 log2 5",
  "proof_steps": "R_c bound OK (C43); R_q sandwich OK given C42, whose proof is defective (C38, C42)",
  "hypothesis_ledger": "Theorem 1(b) for Table II; [21]",
  "cross_statement": "Lemma 4 vs Theorem 4 convention clash; Prop. 8 misstated."},
 "alternate_readings": ["Theorem 4 literal: true.", "Lemma 4 operational: depends on xi_std(C5^{v2}) <= 5 or an asymptotic analogue; not established here."],
 "prover_hint": "unclear", "prover_note": "Rates and theta are not in Mathlib; the finite core is the numeric inequality 1/2 log2 5 < log2(5/2), i.e. 5 < 25/4.",
 "new_claim_suggested": None})

R.append({
 "claim_id": "C45", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.8,
 "severity": None, "category": None, "defect_location": None, "exact_quote": None,
 "evidence": ("No proof in this copy. Independent check with $G^{(m)}=C_5^{\\boxtimes m}$. "
  "Classical: $\\alpha(C_5^{\\boxtimes m})\\le\\vartheta^m=5^{m/2}$, so $\\chi\\ge5^{m/2}$; and $\\chi(C_5^{\\boxtimes2})=5$ (colouring $i+2j$ verified), so $\\chi(C_5^{\\boxtimes 2k})\\le5^k$. The infimum is $\\tfrac12\\log_25$, attained at $m=2$. "
  "Quantum: $\\xi\\ge\\vartheta=5^{m/2}$ in either reading (C41 / Theorem 3). For the upper bound, $\\xi\\le\\chi=5^{m/2}$ at even $m$ holds under the operational reading: colour $G^{(m)}$ and send basis vectors, as the paper notes at l. 57. Under the paper's literal convention, Prop. 8 has to be read as $\\xi(G)\\le\\chi(\\overline G)$. So $R_q(f)\\le R_c(f)=\\tfrac12\\log_25$ and $R_q(f)\\ge\\tfrac12\\log_25$. The claim holds."),
 "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/A6_c5_products.py"],
 "passes": {"restate": "R_q(f) = R_c(f) = 1/2 log2 5 for G^{(m)} = C5^{xm}.", "attack": "chi(C5^{x2}) = 5 and alpha bounded by theta^m; inf at m=2",
  "proof_steps": "absent", "hypothesis_ledger": "Theorem 1(a) for Table I (image)", "cross_statement": "Prop. 8 misstated in the paper's convention (see C39)."},
 "alternate_readings": ["Holds under both xi conventions."], "prover_hint": "unclear",
 "prover_note": "Rates and theta are not in Mathlib; the finite core is chi(C5 x C5) <= 5 via (i,j) -> i+2j mod 5.",
 "new_claim_suggested": None})

for r in R:
    q = r["exact_quote"]
    assert q is None or q in paper, (r["claim_id"], q)
json.dump({"reviews": R}, open(AUD + r"\audit\adversary_A6.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written", len(R))
