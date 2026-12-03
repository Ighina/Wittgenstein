import json
P=open(r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0001-A_missing_theorem_on_dual_spaces\paper.md",encoding='utf-8').read()
R=[]
def rv(**k):
    base=dict(claim_id=None,outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.8,severity=None,category=None,
      defect_location=None,exact_quote=None,evidence="",missing_hypothesis=None,stated_elsewhere=None,counterexample=None,
      checks=[],passes={},alternate_readings=[],prover_hint="unclear",prover_note="",new_claim_suggested=None)
    base.update(k)
    if base["exact_quote"]: assert base["exact_quote"] in P, base["claim_id"]
    R.append(base)
rv(claim_id="C16",confidence=0.85,
 evidence="Cited result ([9] Blecher-Telleman). CP => selfadjoint and CC: real CP maps are selfadjoint ([9, Lemma 2.3]) and a unital CP map has $\\|T\\|_{cb}=\\|T(1)\\|=1$. CC => CP: complexify, $T_c$ is unital and completely contractive on the complex operator system $X_c$ (Ruan's complexification), so CP by the complex result; restricting gives CP of $T$. No defect.",
 passes={"restate":"X real operator system (unital selfadjoint subspace of unital real C*-algebra), T:X->B(H) real-linear, T(1)=1. T CP <=> T CC; then T(x*)=T(x)*.",
  "attack":"Boundary: X=R1 trivial. Real-specific pitfall: unital *contractions* (n=1 only) need not be positive in the real case, but the claim is about complete contractions, so it survives.",
  "proof_steps":"CP=>sa+CC via [9,L2.3]: OK. CC=>CP via complexification: OK (relies on ||T_c||_cb=||T||_cb, standard).",
  "hypothesis_ledger":"Unital used in both directions; operator system (selfadjoint, unital) needed for positivity to make sense. All used.",
  "cross_statement":"Used in C35 for R: A**->A (A** a real C*-algebra, so an operator system): consistent."},
 prover_hint="unclear",prover_note="Not formalisable in Mathlib (no operator systems); cite Blecher-Telleman.")
rv(claim_id="C17",confidence=0.85,
 evidence="Real version of Choi's multiplicative-domain theorem [6, 1.3.12]; proof via Kadison-Schwarz $u(a)^*u(a)\\le u(a^*a)$, which holds for real UCP maps (Stinespring holds in the real case). Hypotheses (UCP, $1_A\\in C$, $u|_C$ *-hom) are the standard ones. No defect.",
 passes={"restate":"u:A->B real UCP (equiv. unital CC by Prop 2.1), C unital C*-subalgebra of A with pi=u|_C a *-homomorphism => u(ac)=u(a)pi(c), u(ca)=pi(c)u(a).",
  "attack":"C=R1 trivial; C=A then u is a *-hom and claim is trivial. No counterexample.",
  "proof_steps":"No proof given; cited from [9,4]. Standard argument valid in real case.",
  "hypothesis_ledger":"UCP gives Schwarz inequality; *-hom on C gives c in multiplicative domain.",
  "cross_statement":"Equivalence 'UCP or unital CC' consistent with C16."},
 prover_hint="unclear",prover_note="Cited standard theorem; no Mathlib support for UCP maps.")
rv(claim_id="C18",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.92,severity="critical",category="Counterexample",
 defect_location="Proposition 2.3 (l. 100) and its proof, l. 102 (the map R)",
 exact_quote="Since φ ∘ T is a contractive real functional for all φ ∈ Ball(Y†), it is clear that T : Min_R(X) → Min_C(Y) is a complete contraction.",
 evidence=("**Statement false.** Take $X=\\ell^1_2(\\mathbb C)$, $Y=\\mathbb C$ (so $\\mathrm{Min}_{\\mathbb C}(Y)=\\mathbb C$), $T(z_1,z_2)=z_1+\\bar z_2$. "
  "$T$ is real linear and $\\|T\\|=1$ ($|z_1+\\bar z_2|\\le|z_1|+|z_2|$). Let $x_1=(1,1)$, $x_2=(i,-i)$. In $M_{1,2}(\\mathrm{Min}_{\\mathbb C}(X))$, "
  "$\\|[x_1\\ x_2]\\|=\\sup_{|w_1|,|w_2|\\le1}\\|[w_1+w_2,\\ i(w_1-w_2)]\\|=\\sup\\sqrt{2(|w_1|^2+|w_2|^2)}=2$, while $[Tx_1\\ Tx_2]=[2\\ 2i]$ has norm $2\\sqrt2$. "
  "So $\\|T_m\\|_{cb}\\ge\\sqrt2>1=\\|T\\|$.\n\n**Proof step wrong.** The map $R:\\mathrm{Min}_{\\mathbb R}(X)\\to\\mathrm{Min}_{\\mathbb C}(Y)$ is not a complete contraction even for $X=Y=\\mathbb C$, $T=\\mathrm{id}$: "
  "$\\|[1\\ i]\\|_{\\mathrm{Min}_{\\mathbb R}(\\mathbb C_r)}=\\sup_{a^2+b^2\\le1}\\|[a\\ b]\\|=1$ but $\\|[1\\ i]\\|_{\\mathbb C}=\\sqrt2$. "
  "The argument tacitly identifies $\\mathrm{Min}_{\\mathbb C}(Y)$ with $\\mathrm{Min}_{\\mathbb R}(Y_r)$, which is false (cf. Example 2: the real operator space structure of $\\mathbb C$ is not minimal). "
  "Real functionals $\\varphi\\circ T$ only control the real Min norm; the complex Min norm needs the complex-valued real-linear maps $\\psi\\circ T$, which split as complex-linear plus conjugate-linear parts. What is true is $\\|T_m\\|_{cb}\\le\\|T_1\\|+\\|T_2\\|\\le 2\\|T\\|$ ($T_1,T_2$ the complex- and conjugate-linear parts), "
  "and $\\|T_m\\|_{cb}=\\|T\\|$ when $T$ is complex linear or conjugate linear.\n\nScript output:\n```\n(a) ||[1,i]|| in Min_R(C_r) = 1.0  in C (=Min_C(C)) = 1.4142135623730951\n(b) ||T|| approx 0.9999999999940307\n    ||[Tx1,Tx2]||_{M_{1,2}(C)} = 2.8284271247461903\n    ||[x1,x2]||_{M_{1,2}(Min_C(l1_2))} = 2.0000000000000004  ratio = 1.414213562373095\n```"),
 counterexample="X = l^1_2(C), Y = C, T(z1,z2) = z1 + conj(z2); x = [(1,1), (i,-i)] in M_{1,2}(Min_C(X)) has norm 2, T_2 x = [2, 2i] has norm 2*sqrt(2); ||T|| = 1.",
 checks=["checks/C18_min_cb_norm.py"],
 passes={"restate":"For every bounded real-linear T: X->Y between complex Banach spaces, sup_n ||T_n: M_n(Min_C X)->M_n(Min_C Y)|| = ||T||.",
  "attack":"Real-linear T on C (az+b conj z) satisfies it; fails on X=l^1_2 with a map mixing a linear and a conjugate-linear coordinate (verified).",
  "proof_steps":"||T||<=||T_m||_cb OK. R: Min_R(X)->Min_C(Y) complete contraction WRONG (fails for T=id_C). Min_C(X)->Min_R(X) CC OK. Composition: inherits WRONG.",
  "hypothesis_ledger":"No stated hypothesis would save the claim: it needs T complex- or conjugate-linear, and q in Thm 4.1 is neither a priori.",
  "cross_statement":"Used in C34 (q completely contractive) for Theorem 4.1; that use is unsupported. Contrasts with Example 2: the real operator space C is not Min_R(C_r)."},
 alternate_readings=["If Min_C(Y) were read as Min_R(Y_r) (real Min of the underlying real space), the statement holds by the Min universal property, but then the Paulsen system / injective envelope I(S(Y)) argument in Theorem 4.1 (complex Min on Y) would not apply as written."],
 prover_hint="refute",prover_note="Witness X=l1_2(C), Y=C, T(z1,z2)=z1+conj z2, row [(1,1),(i,-i)]: complex Min norm 2, image norm 2*sqrt 2.")
rv(claim_id="C30",confidence=0.7,
 evidence="Sketch: $\\mathcal L=\\mathcal L(I(X))$ is an (essential) ideal of $I(S(X))$, since $I(S(X))=\\begin{bmatrix}I_{11}&I(X)\\\\I(X)^*&I_{22}\\end{bmatrix}$ and $I_{11}I(X)\\subset I(X)$. Given the second assertion of [8, Cor 1.8(iii)] ($I(\\mathcal L)\\cong I(S(X))$), the maps $I(\\mathcal L)\\to M(\\mathcal L)\\subset LM(\\mathcal L)\\subset I(\\mathcal L)$ compose to the identity, so the middle map is onto and $I(\\mathcal L)=M(\\mathcal L)$. The word 'Alternatively' is odd (faithfulness already follows from composing to the identity) but harmless. GAP only in brevity.",
 passes={"restate":"X != 0 operator space, W=I(X) as TRO, L=L(W): I(L) = M(L) (real and complex).",
  "attack":"X=0 excluded. X=C: I(X)=C, L=M_2, M(M_2)=M_2=I(M_2): consistent.",
  "proof_steps":"L ideal in I(S(X)): OK. Canonical unital map I(S(X))->LM(L): OK. Composition = id: GAP (asserted). Conclusion: OK.",
  "hypothesis_ledger":"X != 0 needed so L nonzero/essential.","cross_statement":"Feeds C31 real case; consistent."},
 prover_hint="unclear",prover_note="Injective envelopes not in Mathlib; informal argument plausible.")
rv(claim_id="C31",confidence=0.75,
 evidence="Chain $I_{\\mathbb R}(S_{\\mathbb R}(X))=M_{\\mathbb R}(\\mathcal L(W))=M_{\\mathbb C}(\\mathcal L(W))=I(S(E))$: first by real [8, Cor 1.8(iii)] with $W=I_{\\mathbb R}(X)$ ([5, Cor 4.14]); last by complex [8]. $M_{\\mathbb R}=M_{\\mathbb C}$ for a complex C*-algebra: a real double centralizer $(L,R)$ satisfies $L(ia)b=iaR(b)=iL(a)b$, so is complex linear by nondegeneracy. Identifications are of the same concrete object, so inclusions $S_{\\mathbb R}(X)\\subset S(E)\\subset I(S(E))$ are compatible. No defect.",
 passes={"restate":"E != 0 complex operator space, X=E_r: I(S(E)) with the inclusion of S_R(X) is a real injective envelope of S_R(X).",
  "attack":"E=C: S(C)=M_2(C)=I(S(C)); real injective envelope of S_R(C_r) should be M_2(C) viewed as real, consistent with C being the real injective (TRO) envelope of C_r.",
  "proof_steps":"W=I_R(X) by [5]: OK (cited). Real [8] equality: OK given C30. M_R=M_C: OK. Complex [8]: OK.",
  "hypothesis_ledger":"E != 0 used for [8] and M_C=M_R.","cross_statement":"Used in C35 with E=Y (Min structure); consistent."},
 prover_hint="unclear",prover_note="Not formalisable; chain of cited identifications.")
rv(claim_id="C33",confidence=0.55,
 evidence=("The statement is plausible (and, by Godefroy's remark, true in many special cases), but the proof as written relies on $q:Y^{**}\\to Y$ being completely contractive for complex Min structures (l. 203, claim C34), justified by Proposition 2.3, which is false (see C18). The Paulsen-trick step (C35) needs $Q$ to be a unital *complete contraction*, so the proof of the first assertion has an unfilled gap at that point. "
  "The defect is reported on C18/C34. Other notes: 'Paulsen trick in the remark below Corollary 4.5' is a wrong cross-reference (C35); the referenced proof of Theorem 3.3 (1) contains 'J² = I (since (J²)* = -I)' (l. 124), a sign slip (should be $J^2=-I$), outside this batch. The opening 'We adapt the difficult proof of Theorem 3.1, as it is presented in [6, Theorem 4.7.1]' is consistent with Theorem 3.1 being cited from [7]."),
 passes={"restate":"X real Banach, Y=X† admits an isometric complex structure => X admits one, and with it W*=Y complex isometrically, weak* homeomorphically.",
  "attack":"Finite-dim: weak* continuity automatic, true. No counterexample to the statement.",
  "proof_steps":"q contractive projection: OK. q CC (via Prop 2.3): WRONG justification (C34). Reduction to q(u**eta)=uq(eta): OK (cited). Paulsen trick/extension/rigidity/bimodule: OK modulo q CC (C35). Last assertion as in Thm 3.3(1): OK.",
  "hypothesis_ledger":"Isometric complex structure on Y used for Min_C(Y) and u=L_i.",
  "cross_statement":"Depends on C18 (false as stated) through C34."},
 prover_hint="unclear",prover_note="Statement likely true; the proof's q-CC step needs a different justification.")
rv(claim_id="C34",outcome="PROOF_DEFECT",error_detected=True,confidence=0.8,severity="critical",category="Misapplied result",
 defect_location="proof of Theorem 4.1, l. 203",
 exact_quote="and $q$ is a weak$^*$ continuous completely contractive real linear projection by Proposition 2.3",
 evidence=("$q:Y^{**}\\to Y$ is only known to be a real-linear contraction (it is not known to be complex or conjugate linear; that is essentially what is being proved). Proposition 2.3 asserts $\\|T_m\\|_{cb}=\\|T\\|$ for every real-linear $T$ between complex Min spaces, but this is false: $X=\\ell^1_2(\\mathbb C)$, $Y=\\mathbb C$, $T(z_1,z_2)=z_1+\\bar z_2$ has $\\|T\\|=1$, $\\|T_m\\|_{cb}\\ge\\sqrt2$ (checks/C18_min_cb_norm.py). "
  "What does hold is $\\|q\\|_{cb}\\le\\|q_1\\|+\\|q_2\\|\\le2$ (complex- plus conjugate-linear parts), which is not enough: the next step (C35) needs $q$ completely contractive to get a *unital complete contraction* $Q$ on the Paulsen system, and then $R$ UCP (Prop 2.1) and the bimodule property (Thm 2.2). (Using $\\mathrm{Min}(Y)^{**}=\\mathrm{Min}(Y^{**})$ is fine.) So the complete contractivity of $q$ is unsupported and load-bearing."),
 checks=["checks/C18_min_cb_norm.py"],
 passes={"restate":"With Y given complex Min structure (so Y** = Min(Y**)), q: Y**->Y is completely contractive.",
  "attack":"q is a contractive real-linear projection; Prop 2.3 fails for general real-linear contractions (witness above), so nothing about q as stated forces CC.",
  "proof_steps":"Min(Y)** = Min(Y**): OK. Apply Prop 2.3: WRONG (Prop 2.3 false).",
  "hypothesis_ledger":"Would need q complex- or conjugate-linear, which is not available here.",
  "cross_statement":"C18 false -> C34 unsupported -> C35 (Paulsen trick) -> C33."},
 prover_hint="unclear",prover_note="Claim may be true a posteriori (if Thm 4.1 holds, q is complex linear) but the cited justification is invalid; no direct proof known.")
rv(claim_id="C35",outcome="PROOF_DEFECT",error_detected=True,confidence=0.7,severity="minor",category="Cross-statement inconsistency",
 defect_location="proof of Theorem 4.1, l. 211",
 exact_quote="By the 'Paulsen trick' in the remark below Corollary 4.5",
 evidence=("The remark below Corollary 4.5 (l. 255) is about TROs, approximately unital operator algebras and the quaternions; the Paulsen trick is discussed above Lemma 3.5 (l. 177). Wrong cross-reference (minor). "
  "Also 'Q|_{S(Y)} = I|_{S(Y)}' should be $S_{\\mathbb R}(Y)$ (Q is defined on $S_{\\mathbb R}(Y^{**})$), as written two lines later; notational. "
  "Substantive steps are fine given a unital complete contraction $Q$: real injectivity of $A$ extends $Q$; rigidity of $I_{\\mathbb R}(S_{\\mathbb R}(Y))=A$ (Lemma 3.5) gives $R|_A=I_A$; Prop 2.1 gives R UCP; Thm 2.2 with $C=A$ gives bimodule; $R(ia)=R((i1)a)=iR(a)$ gives complex linearity. "
  "But the existence of $Q$ as a *complete contraction* rests on q CC (C34), which relies on the false Prop 2.3: inherited critical gap."),
 passes={"restate":"q CC induces unital CC Q on S_R(Y**); extend to R: A**->A; rigidity => R|_A=id; R UCP and A-bimodule, hence complex linear.",
  "attack":"No counterexample to the steps themselves.",
  "proof_steps":"Paulsen trick: OK if q CC (inherited GAP from C34); cross-ref WRONG (minor). Extension: OK. Rigidity: OK. UCP via Prop 2.1: OK. Bimodule via Thm 2.2: OK. Complex linearity: OK.",
  "hypothesis_ledger":"Thm 2.2 hypotheses: R UCP, C=A unital subalgebra of A**, R|_A = id a *-hom: satisfied.",
  "cross_statement":"Depends on C34/C18 for complete contractivity of q."},
 prover_hint="unclear",prover_note="Informal operator-algebra argument; correct modulo q being completely contractive.")
json.dump({"reviews":R},open(r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0001-A_missing_theorem_on_dual_spaces\math-audit-v5-bal\audit\adversary_A3.json","w",encoding='utf-8'),ensure_ascii=False,indent=1)
print("ok",len(R))
