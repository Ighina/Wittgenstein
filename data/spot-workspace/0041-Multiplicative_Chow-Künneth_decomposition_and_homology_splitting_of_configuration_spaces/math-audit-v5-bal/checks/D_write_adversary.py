import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = open('../paper.md', encoding='utf-8').read()
q24 = r"so also \( R^1 j'_*(V_{a-b} \boxtimes \mathbb{Q})_\xi \) is one-dimensional"
q25 = "Then again the stalk (R¹j'∗(Vₐ ⊠ Q))η is one-dimensional and the left vertical map is an isomorphism."
for q in (q24, q25):
    assert q in P, q
stalk_out = "n=0: H0 stalk=1, H1 stalk=1, stalk at xi = 2; n=2: 1,1,2; n=4: 1,1,2; n=10: 1,1,2"
R = []
R.append(dict(claim_id="C24", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
 category="Invalid inference",
 defect_location="§3.9, last sentence (stalk of R^1 j'_* at the maximally degenerate point ξ)",
 exact_quote=q24,
 evidence=("At ξ=(∞,∞) we have $j'=i\\times i$, so by Künneth $(R^1j'_*(V_n\\boxtimes\\mathbb Q))_\\xi=(R^1i_*V_n)_\\infty\\otimes(R^0i_*\\mathbb Q)_\\infty\\oplus(R^0i_*V_n)_\\infty\\otimes(R^1i_*\\mathbb Q)_\\infty$. "
  "The local group at the cusp is $\\{\\pm1\\}\\times T^{\\mathbb Z}$; for even $n$, $T$-invariants and $T$-coinvariants of $\\mathrm{Sym}^n$ are both 1-dimensional, and $(R^1i_*\\mathbb Q)_\\infty=\\mathbb Q$ (punctured-disc link). "
  "So the stalk at ξ is **2-dimensional**, not 1-dimensional. The premise ('stalk of $R^1i_*V_a$ at infinity is one-dimensional') is right, but 'so also' does not follow at ξ, because the $R^0\\otimes R^1$ term is missed. That sentence is correct only at a point of the form (∞, interior), which is exactly the point η used in §3.10. "
  "Script checks/C24_stalk_dims.py: `" + stalk_out + "`. "
  "This does not hurt Watanabe's argument: the image of $H^1(A_1\\times A_1,V_{a-b}\\boxtimes\\mathbb Q)=H^1(M_{1,1},V_{a-b})$ lies in the 1-dimensional $R^1\\otimes R^0$ component, so the defect is minor. "
  "There are also twist slips in the same paragraph, which are notation only and not flagged: '$H^1(A_{1,1},V_{a,b})(-1)\\cong S_{a-b+2}(-b)\\oplus\\mathbb Q(-1-a)$' leaves off the $(-1)$ (Prop. 3.5 gives this without the twist, so after $(-1)$ it should read $S_{a-b+2}(-1-b)\\oplus\\mathbb Q(-2-a)$), and 'summand $\\mathbb Q(-2-a)$ of $H^1(A_{1,1},V_{a,b})$' also leaves off $(-1)$. The $H^3(A_2)$ terms are twisted correctly, so the bookkeeping that matters is consistent."),
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="any even n=a-b>=0: stalk at ξ has dimension 1+1=2",
 checks=["checks/C24_stalk_dims.py"],
 passes=dict(restate="The relevant summands of H^3(A_2,V_{a,b}) are S_{a-b+2}(-1-b)^{s_{a+b+4}} ⊕ Q(-2-a)^{s_{a+b+4}}, plus one more Q(-2-a) if b=0. Watanabe: Gysin is injective on the Eisenstein summand when a>b and s_{a+b+4}>0. Stalk claims at ξ.",
  attack="Künneth at ξ, computed explicitly: dimension 2. The twists agree with Prop 3.5 once the missing (-1) is restored.",
  proof_steps="H^3 summands: citation [Pet15], weights consistent (S_{a-b+2}(-1-b) has weight a+b+3). OK. 'remaining terms irrelevant': citation, GAP. R^1 i_*V_a 1-dim: OK. 'so also ... at ξ 1-dim': WRONG (it is 2-dim), not load-bearing.",
  hypothesis_ledger="λ even, a>b, s_{a+b+4}>0 (Watanabe). Everything else is cited.",
  cross_statement="The twists in 'H^1(A11,V)(-1) ≅ S(-b)⊕Q(-1-a)' conflict with Prop 3.5 (typo-level). The 3.10 analogue at η is correct."),
 alternate_readings=["If ξ were read as (∞, interior point), the claim would be true, but the paper defines ξ as the maximally degenerate point."],
 prover_hint="refute", prover_note="Künneth at (∞,∞): T-invariants ⊗ H^1(Z,Q) plus T-coinvariants ⊗ Q gives 2 dimensions.", new_claim_suggested=None))
R.append(dict(claim_id="C25", outcome="PROOF_DEFECT", error_detected=True, confidence=0.70, severity="minor",
 category="Invalid inference",
 defect_location="proof of 3.10, sentence after the diagram (left vertical map)",
 exact_quote=q25,
 evidence=("The left vertical map is $H^1(A_1\\times A_1,V_a\\boxtimes\\mathbb Q)\\to(R^1j'_*(V_a\\boxtimes\\mathbb Q))_\\eta$. By Eichler–Shimura the source is $H^1(M_{1,1},V_a)=S_{a+2}\\oplus\\mathbb Q(-1-a)$, of dimension $2s_{a+2}+1$. The target is 1-dimensional (correct at η=(∞, interior)). "
  "So the map is **not** an isomorphism whenever $s_{a+2}>0$, e.g. $a=10$ (source 3-dim, $s_{12}=1$), and $a=10$ is exactly the case Theorem 3.13 uses for $(10,0)$. Cusp classes restrict to zero at the boundary. "
  "The repair is local: what the argument needs is that the map restricted to the Eisenstein summand $\\mathbb Q(-1-a)$ is an isomorphism, which holds because that summand is detected at the cusp. The proposition survives. "
  "The rest of the proof checks out. The Klingen shape is the stabiliser of ⟨e1⟩ (columns 2 and 4 have zero third entry, row 3 is (0,0,*,0)). The Levi is GL1×SL2 on (1,3)/(2,4). Its intersection with SL2×SL2 is Borel×SL2, matching η. Kostant weights were verified in checks/C26_kostant.py. Harder's formula collapses to $H^3(u)$. u_H is 1-dimensional and $H^1(u_H,V_a\\boxtimes\\mathbb Q)$ is 1-dimensional. The Gysin map is dual to the restriction of the highest-weight line $e_1^a\\in\\mathrm{Sym}^aW_1\\subset V_{a,0}$, which is nonzero."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample="a=10: dim H^1(A_1×A_1,V_10⊠Q)=3 vs stalk dim 1",
 checks=["checks/C26_kostant.py", "checks/C24_stalk_dims.py"],
 passes=dict(restate="For a>0 even, Gysin H^1(A_{1,1},V_{a,0})(-1)→H^3(A_2,V_{a,0}) is injective on Q(-2-a).",
  attack="Checked a in {2,…,12} against the 3.13 table. The statement is consistent with Theorem 3.13 ((a,0) gives 0 except the cusp part at a=10).",
  proof_steps="diagram commutes: OK (cited). stalk at η 1-dim: OK. 'left vertical map iso': WRONG for s_{a+2}>0, but fixable by restricting to the Eisenstein summand. Klingen choice and f(η) on the 1-dim stratum: OK. Harder→H^3(u): OK (C26). u_H calculation: OK. Poincaré dual of an isomorphism: OK (C27).",
  hypothesis_ledger="b=0 is used so that V_a⊠Q ⊂ f^*V_{a,0} with no twist and so that H^0(u,V_{a,0})=Sym^0. a even is used so that ±1 acts trivially and odd Sym^{a+1} has no SL2(Z)-cohomology.",
  cross_statement="Consistent with 3.9 (an extra Q(-2-a) in H^3 when b=0) and with 3.13."),
 alternate_readings=["'isomorphism' read as 'isomorphism on the Eisenstein summand': then it is true."],
 prover_hint="prove", prover_note="Statement is sound. Restrict the left vertical map to the Eisenstein line, then use Kostant plus duality.", new_claim_suggested=None))
R.append(dict(claim_id="C26", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("Kostant for the Klingen parabolic: Levi SL2 on root 2e2, ρ=(2,1), and $W^P$ representatives of length 0–3. Script checks/C26_kostant.py gives "
  "(10,0): q0 Sym^0 (G_m wt 10), q1 Sym^11 (wt −1), q2 Sym^11 (wt −3), q3 Sym^0 (wt −14). (11,1): q0 Sym^1, q1,q2 Sym^12, q3 Sym^1. "
  "This matches the paper: Sym^b for q=0,3 and Sym^{a+1} for q=1,2. For b=0 and a even, Sym^{a+1} is odd, so −1∈SL2(Z) acts by −1 and kills it. $H^p(SL_2(\\mathbb Z),\\mathbb Q)=0$ for p>0. "
  "So only (p,q)=(0,3) survives, and the G_m weight −a−4 is even, so ±1 acts trivially. The sum equals $H^3(u,V_{a,0})$."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C26_kostant.py"],
 passes=dict(restate="⊕_{p+q=3}H^p(M(Z),H^q(u,V_{a,0})) = H^3(u,V_{a,0}) for a even.", attack="Computed Kostant weights; checked the ±1 factor of M(Z).",
  proof_steps="Kostant: OK. Odd Sym has no rational cohomology: OK. vcd SL2(Z)=1 so H^3(M(Z),Q)=0: OK.", hypothesis_ledger="b=0 and a even are both used.", cross_statement="Consistent with Pet16 §5 as described."),
 alternate_readings=[], prover_hint="prove", prover_note="Weyl-group computation over W^P plus the parity of Sym^{a+1}.", new_claim_suggested=None))
R.append(dict(claim_id="C27", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("The intersection of the Klingen parabolic (the stabiliser of ⟨e1⟩) with the image of SL2×SL2 forces c=0 in the (1,3) block and puts no condition on the (2,4) block, which gives Borel×SL2. "
  "Harder for H: p+q=1, $H^1(M_H(\\mathbb Z),H^0(u_H))=H^1(SL_2(\\mathbb Z)\\times\\pm1,\\mathbb Q)=0$, so the stalk is $H^0(M_H(\\mathbb Z),H^1(u_H,V_a\\boxtimes\\mathbb Q))$. This is 1-dimensional (weight −a−2, even). "
  "Degree check for duality: dim u=3, dim u_H=1, codimension 2, so the Gysin map shifts H^1 to H^3, and it is dual to restriction on H^0. "
  "$H^0(u,V_{a,0})$ is the highest-weight line $e_1^a$, which lies in $\\mathrm{Sym}^aW_1=V_a\\boxtimes\\mathbb Q$, so the restriction is nonzero and hence an isomorphism of 1-dimensional spaces. "
  "Wording slip ('nothing by' for 'nothing but'), not mathematical."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="Gysin H^1(u_H,V_a⊠Q)→H^3(u,V_{a,0}) is an isomorphism of 1-dimensional spaces.", attack="Degree and duality check; located the highest-weight vector.",
  proof_steps="intersection = Borel×SL2: OK. stalk ≅ H^1(u_H): OK. Gysin = PD of restriction: GAP (asserted; standard). restriction iso: OK.",
  hypothesis_ledger="b=0 makes H^0(u,V)=Sym^0 1-dimensional.", cross_statement="Consistent with C26."),
 alternate_readings=[], prover_hint="prove", prover_note="Highest-weight vector e1^a lies in the V_a⊠Q factor.", new_claim_suggested=None))
R.append(dict(claim_id="C28", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("checks/C30_cases.py enumerates even λ=(a,b) with a>b and a+b≤12 satisfying $s_{a-b+2}>0$ and $s_{a+b+4}>0$: the only one is `[(11, 1)]`. The candidates with a−b≥10 are (10,0) (s14=0), (11,1) (s12=s16=1) and (12,0) (s14=0). Uniqueness and minimality are true. "
  "Notes, not flagged: (i) the twist slip '(−1) ≅ S_{a-b+2}(-b) ⊕ Q(-1-a)' should read S(−1−b)⊕Q(−2−a), as in 3.9. "
  "(ii) Literally, 'the Gysin map is always nonzero on the second summand Q(-1-a)' is false: for b>0 and s_{a+b+4}=0, H^3(A_2) has no Q(−2−a) constituent, so the map is zero there, and Theorem 3.13 relies on exactly that (Q(−a−2) survives). Read charitably, as 'whenever it can be', with the conditions of 3.9/3.10 (s_{a+b+4}>0 or b=0), it is right, and the next sentence uses that phrasing."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C30_cases.py"],
 passes=dict(restate="(11,1) is the unique even (a,b), a>b, a+b≤12, with s_{a-b+2}>0 and s_{a+b+4}>0.", attack="Exhaustive enumeration.",
  proof_steps="table of s_k: OK.", hypothesis_ledger="λ even, a>b.", cross_statement="The word 'always' in 3.11 conflicts with 3.13 under the literal reading only."),
 alternate_readings=["'always nonzero' literal: false (b>0, s_{a+b+4}=0)", "'always nonzero when the target has the constituent': true"],
 prover_hint="prove", prover_note="Finite enumeration with the s_k dimension formula (decide).", new_claim_suggested=None))
R.append(dict(claim_id="C29", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.7, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("Weights: $S_{12}$ has weight 11, so $S_{12}(-2)$ has weight 15 = 3+|λ|, pure in $H^{15}=H^{3+12}$. If the Gysin map vanished on $S_{12}(-2)\\subset H^1(A_{1,1},V_{11,1})(-1)$, the summand $S_{12}(-2)^{s_{16}}$ of $H^3(A_2,V_{11,1})$ would not be hit, giving $S_{12}(-2)$ in $H^3(M_2)$. Using $H^3$ rather than $H^2$ is correct, since in $H^{14}$ the class would not be pure. "
  "Deligne 3.2.17 (image of $H^k(\\bar X)$ equals $W_kH^k(X)$) applies. Slip: the sentence 'class in $H^{15}(M_{2,12})$ not pushed forward from the boundary' and '[CLP23] says $H^{15}(M_{2,12},\\mathbf Q)$ is generated by cycles pushed forward from the boundary' must refer to $\\overline M_{2,12}$. Pushforwards from the boundary of $\\overline M$ do not live on the open $M_{2,12}$. With $\\overline M$ the argument closes: boundary pushforwards restrict to 0 on the interior, so restriction is zero on $H^{15}$, a contradiction. "
  "The argument also depends on Leray degeneration and on V_{11,1} appearing in the fibre cohomology (Thm 1.15, not in the excerpt), and on the content of CLP23 Lemma 7.3 (not checkable here). The first sentence of 3.12 is missing its verb ('can be resolved')."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="Gysin on S_12(-2) for V_{11,1} is nonzero, by contradiction via the weights of H^15(M_{2,12}).", attack="Weight and degree bookkeeping; checked which group carries the class.",
  proof_steps="S_12(-2) ⊂ H^3(M2): OK. Leray → H^15: GAP (relies on Thm 1.15). pure ⇒ image of H^15(M̄): OK. M vs M̄ slip: typo-level. CLP23: citation.",
  hypothesis_ledger="Leray degeneration; multiplicity of V_{11,1} in the fibre.", cross_statement="Consistent with 3.9 (the S_{a-b+2}(-1-b) term)."),
 alternate_readings=["literal 'H^15(M_{2,12}) generated by boundary pushforwards' is incoherent; the intended M̄_{2,12} reading is sound"],
 prover_hint="unclear", prover_note="Depends on CLP23 Lemma 7.3 and Leray degeneration; not formalizable.", new_claim_suggested=None))
R.append(dict(claim_id="C30", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.82, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("H^2(M_2)=coker(G_0) ⊕ ker(G_1). The coker for a=b has dimension s_{2b+4}−1, which is 0 for b≤6 (s_4=s_8=0, s_12=s_16=1). The Eisenstein summand Q(−2−a) survives iff b>0 and s_{a+b+4}=0, i.e. a+b∉{8,12}. The cusp summand survives only at (10,0), as S_12(−1); at (11,1) it is killed by 3.12. "
  "checks/C30_cases.py compares this LES reduction with the theorem's table for all even (a,b), a+b≤12: no mismatches ('all cases checked'). "
  "λ=0: 3.7's formula gives H^2(A_2,Q)=0 although actually H^2(A_2,Q)=Q(−1). The theorem's value H^2(M_2,Q)=0 is still correct, since Q(−1)→Q(−1) is an isomorphism. "
  "Minor issues inherited from the proof, already reported at C24 and C25, do not affect the result."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C30_cases.py"],
 passes=dict(restate="Table of H^2(M_2,V_λ) for even λ, |λ|≤12.", attack="Exhaustive case check; λ=0 and boundary cases (10,0), (12,0), (11,1), (6,6).",
  proof_steps="LES splitting: GAP (up to semisimplification, stated). Gysin_0 nonzero [Pet16]: cited. Watanabe and 3.10: OK. 3.12: OK.",
  hypothesis_ledger="λ even, a+b≤12 (used to make s_{a+b+4}≤1 and to isolate (11,1)).", cross_statement="Consistent with 3.5, 3.7, 3.9, 3.10 and 3.11."),
 alternate_readings=[], prover_hint="prove", prover_note="Finite case reduction with the s_k formula; decide over a+b≤12.", new_claim_suggested=None))
json.dump({"reviews": R}, open('audit/adversary_D.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("ok", len(R))
