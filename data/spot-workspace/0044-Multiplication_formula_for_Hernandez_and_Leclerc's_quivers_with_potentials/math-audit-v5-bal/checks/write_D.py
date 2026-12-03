import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf8').read()

CE = ("Type A2 (simply-laced, standing assumption l. 13), $b_{ii}=2$, $b_{12}=b_{21}=-1$. In $\\Gamma^-$ "
      "(vertices $(i,r)$, $r\\le -1$) there is an arrow $x=(1,-1)\\to y=(2,-2)$ and no arrow $y\\to x$ "
      "($\\Gamma^-$ has no 2-cycles; relations are cyclic derivatives, paths of length $\\ge 2$). "
      "Take $M_1=S_x$, $M_2=S_y$ (1-dim simple A-modules). Then $\\dim\\mathrm{Ext}^1_A(M_1,M_2)=1$ "
      "(the indecomposable $Y$ with $0\\to S_y\\to Y\\to S_x\\to 0$), $\\mathrm{Ext}^1_A(M_2,M_1)=0$. "
      "$F_{S_x}=1+v_x$, $F_{S_y}=1+v_y$, $F_Y=1+v_y+v_xv_y$ (submodules of $Y$: $0,S_y,Y$). "
      "Theorem 3.2: LHS $=(1+v_x)(1+v_y)$, RHS $=F_Y$; LHS$-$RHS $=v_x\\ne0$.")
OUT = ("checks/C17_simples_counterexample.py output:\n```\narrow x->y: True  arrow y->x: False\n"
       "2-cycles in Gamma^-: []\ndim Ext^1(M1=S_x,M2=S_y) = 1  dim Ext^1(M2,M1) = 0\n"
       "LHS = v_x*v_y + v_x + v_y + 1  RHS = v_x*v_y + v_y + 1  LHS-RHS = v_x\n"
       "L1 = [(0, 0), (0, 1), (1, 1)]  L2 = [(1, 0)]  chi(L2) = 1  ... PE(M2,M1)=empty\n"
       "(3.17) with Y1 split: -v_x*v_y - v_y - 1 != 0\n(3.17) with Y1 absent: v_x != 0\n```")
MH = ("Ext-symmetry with a non-degenerate bifunctorial pairing "
      "$\\mathrm{Ext}^1_A(M_1,M_2)\\times\\mathrm{Ext}^1_A(M_2,M_1)\\to\\mathbb C$ (the 2-CY-type property "
      "GLS07 Prop. 2.5.2 rests on), e.g. $M_i=\\Phi(N_i)$ with $N_i$ locally free plus a functorial version of (2.5)")
SE = ("Prop 2.1 (l. 108) assumes local freeness over $\\Pi(l)$, but Theorem 3.2 (l. 321) says only 'two modules "
      "over A'. Under the reading $l=1$ the simples above are trivially locally free, so even Prop 2.1's hypothesis "
      "would not exclude the witness: graded Ext over $\\widetilde\\Pi$-gmod is not symmetric (arrows "
      "$\\alpha_{ij},\\alpha_{ji}$ both have degree $-1$), so (2.5)/(3.2) itself looks doubtful without a degree shift.")
R = []


def rv(**k):
    base = dict(outcome=None, error_detected=False, confidence=0.0, severity=None, category=None,
                defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, checks=[], passes={}, alternate_readings=[],
                prover_hint="unclear", prover_note="", new_claim_suggested=None)
    base.update(k)
    if base['exact_quote']:
        assert base['exact_quote'] in paper, base['claim_id']
    R.append(base)


CHK = ["checks/C17_simples_counterexample.py"]
rv(claim_id="C17", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="critical",
   category="Counterexample",
   defect_location="Theorem 3.2 statement (l. 321-325); root cause the duality (3.2) (l. 239) and its use in (3.13)-(3.14) (l. 384-389)",
   exact_quote="Theorem 3.2. Let \\(M_1, M_2\\) be two modules over \\(A\\), then",
   evidence=CE + "\n\n" + OUT + "\n\nThe proof fails at (3.14): $L_2=\\{(\\eta,S_x,0)\\}$ has $\\chi=1$ but "
   "$C=\\varnothing$ because $\\mathbb PE(M_2,M_1)=\\varnothing$; surjectivity of $C\\to L_2$ needs the "
   "non-degenerate pairing behind (3.13), i.e. (3.2), which fails for these A-modules. Under the reversed Ext "
   "convention LHS $=0$, RHS $=F_Y$: still false.",
   missing_hypothesis=MH, stated_elsewhere=SE, counterexample=CE, checks=CHK,
   passes={"restate": "For all f.d. A-modules M1,M2: chi(PExt(M1,M2)) F_{M1}F_{M2} = sum_Y (chi(PExt(M1,M2)_Y)+chi(PExt(M2,M1)_Y)) F_Y.",
           "attack": "Smallest instance: two simples joined by one arrow of Gamma^-; fails (difference v_x).",
           "proof_steps": "(3.9) OK (GLS07 7.4.1); (3.11) OK given Lemma 3.1; (3.12) def OK; (3.13) WRONG for general A (needs 2-CY pairing); (3.14) WRONG (C->L2 not surjective); (3.15) OK given (3.13); (3.16) summation OK.",
           "hypothesis_ledger": "Statement has no hypothesis; proof uses (3.2)/(2.5), which needs local freeness (Prop 2.1) and in fact a functorial non-degenerate pairing; finite-dimensionality implicit (l. 211).",
           "cross_statement": "Theorem 3.2 is stated more generally than Prop 2.1, which supplies (3.2). Side note: Lemma 3.1's final iso to Hom_A(M2, M_1|W/W') has source/target muddled (should be maps T'->W/W'); not load-bearing for chi."},
   alternate_readings=["Ext^1(M1,M2) classifying 0->M1->?->M2->0: LHS=0, RHS=F_Y, still false",
                       "Restricting to M_i = Phi(locally free): l=1 makes simples locally free, so the witness may survive; if l>=2 rank conditions are forced, unresolved"],
   prover_hint="refute", prover_note="Witness M1=S_(1,-1), M2=S_(2,-2) in type A2; F-polynomials differ by v_x.")
rv(claim_id="C20", outcome="MISSING_HYPOTHESIS", error_detected=True, confidence=0.78, severity="critical",
   category="Misapplied result", defect_location="§3.2, (3.13) (l. 384-385)",
   exact_quote="By [GLS07, Proposition 2.5.2], we have",
   evidence="GLS07 Prop. 2.5.2 is proved for modules over a preprojective algebra using Crawley-Boevey's "
   "bifunctorial non-degenerate form $\\mathrm{Ext}^1(M,N)\\cong D\\mathrm{Ext}^1(N,M)$. For $A$ no such pairing "
   "exists in general: in the C17 witness $\\mathrm{Ext}^1_A(S_x,S_y)=\\mathbb C$, $\\mathrm{Ext}^1_A(S_y,S_x)=0$. "
   "The form of (3.13) the proof uses in (3.14)-(3.15), $(T',W')\\in\\mathrm{Im}\\,q_\\eta\\iff\\eta\\perp "
   "E(M_2,M_1)_{W',T'}$, fails: for $T'=S_x$, $W'=0$, $E(M_1,M_2)_{T',W'}=0$ but "
   "${}^\\perp E(M_2,M_1)_{W',T'}={}^\\perp 0=\\mathrm{Ext}^1_A(M_1,M_2)=\\mathbb C$. The literal (3.13) reads "
   "$0=0$ here only because $\\mathrm{Ext}^1(M_2,M_1)=0$; without a non-degenerate pairing $\\perp$ is not even "
   "well defined.\n\n" + OUT,
   missing_hypothesis=MH, stated_elsewhere=SE, counterexample=CE, checks=CHK,
   passes={"restate": "For submodules (T',W'), E(M1,M2)_{T',W'}^perp = E(M2,M1)_{W',T'} w.r.t. the pairing from (3.2).",
           "attack": "Non-symmetric Ext between simples of Gamma^- breaks the perp-equivalence.",
           "proof_steps": "'ours is a special case' of GLS07 Lemma 2.4.1: GAP (diagram comparison only); application of Prop 2.5.2: WRONG outside the 2-CY setting.",
           "hypothesis_ledger": "Needs a bifunctorial non-degenerate pairing; the paper only provides an abstract iso (2.5) for locally free modules.",
           "cross_statement": "Depends on (3.2), whose source Prop 2.1 is restricted to locally free modules; Theorem 3.2 drops that."},
   alternate_readings=["If M_i are restricted to modules where a functorial 2-CY pairing holds, (3.13) plausibly follows as in GLS07"],
   prover_hint="refute", prover_note="Same simples witness: perp-equivalence fails at (T',W')=(S_x,0).")
rv(claim_id="C21", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.86, severity="critical",
   category="Invalid inference", defect_location="§3.2, surjectivity of C -> L2 and (3.14) (l. 387-389)",
   exact_quote="This implies that the map $C \\to L_2$, defined by mapping $(\\eta, T', W', \\eta', V')$ to $(\\eta, T', W')$, is surjective.",
   evidence="In the C17 witness, $L_1\\sqcup L_2=\\{\\eta\\}\\times\\mathrm{Gr}(S_x)\\times\\mathrm{Gr}(S_y)$ (4 points); "
   "$\\mathrm{Im}\\,q_\\eta=\\{(0,0),(0,S_y),(S_x,S_y)\\}$, so $L_2=\\{(\\eta,S_x,0)\\}$, $\\chi(L_2)=1$; but "
   "$EF(M_2,M_1)=\\varnothing$ (as $\\mathbb PE(M_2,M_1)=\\varnothing$), hence $C=\\varnothing$, $\\chi(C)=0\\ne1$. "
   "Surjectivity is derived from (3.13) via non-degeneracy of the pairing, unavailable for general A-modules. "
   "Given a genuine non-degenerate pairing satisfying (3.13), the step and the GLS07 5.6.1 fibre argument are fine.\n\n" + OUT,
   missing_hypothesis=MH, counterexample=CE, checks=CHK,
   passes={"restate": "C->L2 surjective with fibres of chi 1, so chi(L2)=chi(C).",
           "attack": "Simples witness: L2 nonempty, C empty.",
           "proof_steps": "surjectivity: WRONG without pairing; fibre = bundle over P(E(M2,M1)_{W',T'}) minus hyperplane: OK given (3.13).",
           "hypothesis_ledger": "Uses (3.13) and non-degeneracy; neither holds for arbitrary A-modules.",
           "cross_statement": "Index conventions V'∩T=T' (sub M1-part) vs E(M2,M1)_{W',T'} are consistent."},
   prover_hint="refute", prover_note="chi(L2)=1, chi(C)=0 for M1=S_x, M2=S_y.")
rv(claim_id="C22", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.72,
   evidence="Given (3.13) with a non-degenerate pairing: for $(\\eta',V')\\in EF(M_2,M_1)$, $\\eta'\\in "
   "E(M_2,M_1)_{W',T'}$, so any $\\eta$ with $(\\eta,\\eta')\\ne0$ lies outside ${}^\\perp E(M_2,M_1)_{W',T'}="
   "E(M_1,M_2)_{T',W'}$, i.e. $(\\eta,T',W')\\in L_2$; the fibre is $\\mathbb PE(M_1,M_2)$ minus the hyperplane "
   "$\\mathbb P({}^\\perp\\eta')$ ($\\eta'\\ne0$ as a projective point), an affine space with $\\chi=1$. "
   "'${}^\\perp d'$' is a typo for ${}^\\perp\\eta'$. In the C17 witness both sides are 0, so no counterexample "
   "at this step; validity is conditional on C20.",
   passes={"restate": "pr: C->EF(M2,M1) has fibres P(E(M1,M2)) minus P(perp eta'), so chi(C)=chi(EF(M2,M1)).",
           "attack": "Simples witness: 0=0. Surjectivity of pr needs non-degeneracy (perp eta' a proper hyperplane).",
           "proof_steps": "fibre identification OK given (3.13); affine => chi 1 OK; fibrewise chi additivity OK.",
           "hypothesis_ledger": "Inherits the non-degenerate pairing from (3.2)/(3.13).",
           "cross_statement": "Conditional on C20."},
   prover_hint="unclear", prover_note="Sound modulo (3.13) and a non-degenerate Ext pairing; not formalisable (Euler characteristics).")
rv(claim_id="C23", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.8, severity="critical",
   category="Counterexample",
   defect_location="(3.16) (l. 398-404); the summation itself is valid, the false input is (3.14)",
   exact_quote="To sum up, we get",
   evidence="Summation: $\\chi(\\mathbb PE\\times\\mathrm{Gr}\\times\\mathrm{Gr})=\\chi(L_1)+\\chi(L_2)="
   "\\chi(EF(M_1,M_2))+\\chi(EF(M_2,M_1))$ plus (3.9) for both orders gives (3.16) correctly; it does not even "
   "need $\\chi(\\mathbb PE(M_1,M_2))=\\chi(\\mathbb PE(M_2,M_1))$. But (3.16) is false for the C17 witness at "
   "$\\beta=e_x$: LHS $=1\\cdot\\chi(\\mathrm{Gr}_{e_x}S_x)\\chi(\\mathrm{Gr}_0S_y)=1$, RHS $=\\chi(\\mathrm{Gr}_{e_x}Y)=0$. "
   "Root defect at (3.14) (C21) / (3.13) (C20).\n\n" + OUT,
   missing_hypothesis=MH, counterexample=CE, checks=CHK,
   passes={"restate": "Coefficientwise (per beta) version of Thm 3.2.",
           "attack": "beta=e_x in the simples witness: 1 vs 0.",
           "proof_steps": "additivity OK; uses (3.9),(3.11) OK, (3.14) WRONG, (3.15) OK-conditional.",
           "hypothesis_ledger": "Same as C17.", "cross_statement": "Defect inherited from C21."},
   prover_hint="refute", prover_note="beta=e_x with M1=S_x, M2=S_y: LHS 1, RHS 0.")
rv(claim_id="C24", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.86, severity="critical",
   category="Counterexample", defect_location="(3.17) (l. 406-413)",
   exact_quote="In particular, when \\(\\mathrm{Ext}^1_A(M_1, M_2) = 1\\), we obtain",
   evidence="Reading 'Ext = 1' as dim = 1. The derivation from Thm 3.2 silently uses "
   "$\\dim\\mathrm{Ext}^1(M_2,M_1)=1$ (via (3.2)) so that $Y_1$ exists. In the C17 witness "
   "$\\dim\\mathrm{Ext}^1_A(S_x,S_y)=1$, $\\mathrm{Ext}^1_A(S_y,S_x)=0$: there is no non-split $Y_1$; "
   "$F_{S_x}F_{S_y}-F_{Y_2}=v_x\\ne0$, and taking $Y_1=M_1\\oplus M_2$ (split) also fails. Labels are otherwise "
   "consistent: $Y_2\\leftrightarrow\\mathrm{Ext}^1(M_1,M_2)$, $Y_1\\leftrightarrow\\mathrm{Ext}^1(M_2,M_1)$.\n\n" + OUT,
   missing_hypothesis=MH, stated_elsewhere=SE, counterexample=CE, checks=CHK,
   passes={"restate": "dim Ext^1(M1,M2)=1 => F_{M1}F_{M2}=F_{Y1}+F_{Y2}, Y1,Y2 middle terms of the non-split extensions in the two directions.",
           "attack": "Simples witness fails.",
           "proof_steps": "specialisation of Thm 3.2 with P^0 points: OK given Thm 3.2 and (3.2).",
           "hypothesis_ledger": "Needs (3.2) to make Ext^1(M2,M1) 1-dim; not stated.",
           "cross_statement": "Inherits C17."},
   alternate_readings=["'Ext=1' literally is meaningless; dim reading taken (assumptions.md)"],
   prover_hint="refute", prover_note="M1=S_(1,-1), M2=S_(2,-2) type A2: Y1 does not exist, product = F_{Y2}+v_x.")
json.dump({"reviews": R}, open(os.path.join(AUD, 'audit', 'adversary_D.json'), 'w', encoding='utf8'),
          indent=1, ensure_ascii=False)
print("ok", len(R))
