import json, os
A = r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0020-Shafarevich-Tate_groups_of_holomorphic_Lagrangian_fibrations_II\math-audit-v5-bal"
paper = open(os.path.join(os.path.dirname(A), "paper.md"), encoding="utf8").read()


def R(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.7, severity=None, category=None,
                defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=[], passes={}, alternate_readings=[], prover_hint="unclear",
                prover_note="", new_claim_suggested=None)
    base.update(k)
    return base


Q39 = "By the implication (1) ⇒ (2), the manifold X^φ is projective as well."
Q40 = "2. A twist \\( X^\\varphi \\) with respect to \\( \\varphi \\in \\Sha' \\) is projective if and only if \\( \\varphi \\) is torsion."
for q in (Q39, Q40):
    assert q in paper, q

reviews = [
R(claim_id="C33", confidence=0.62, prover_hint="unclear",
  evidence=("No counterexample found; the statement is plausible, but Step 1 (l. 344) holds only under unstated regularity. "
   "'We can extend K' to a line bundle K on S' is false for a general variety S: for the quadric cone $S=\\{xy=z^2\\}$ and $S'=S\\setminus\\{0\\}$, "
   "$\\mathrm{Pic}(S')\\cong\\mathbb Z/2$ (the ruling) while $\\mathrm{Pic}(S)=0$, so a line bundle on $S'$ need not extend. "
   "'isomorphic outside codim $\\ge2$ of $Y$, hence isomorphic' needs $Y$ normal (or $S_2$). The lemma assumes only 'varieties'. "
   "I tried to build a counterexample to the lemma itself: (i) $Y=S$, $\\pi=\\mathrm{id}$ is trivially fine; (ii) a free $\\mathbb Z/2$ quotient of $\\mathbb C^2\\times E$ over the $A_1$ cone is not flat over $S$; "
   "(iii) $Y=S\\times E$ with $S$ two planes glued at a point forces $M$ trivial. None works, so this is a GAP, not a finding. "
   "In the only application (C35) $S=B^{reg}\\cap U_{ij}$ is smooth and $Y=X_{ij}$ is smooth, so Step 1 is valid there. "
   "Step 2: making $s$ uniform along the components of $\\Delta$ is unargued but fillable: the locus where $M^s_b$ is trivial is closed, and Baire over countably many $s$ finishes it. Note also that the lemma is algebraic, while C35 applies it to analytic germs."),
  passes={"restate": "proper flat $\\pi:Y\\to S$, $h^0(O_{Y_b})=1$ off codim 2; $M$ trivial on smooth fibres and in $\\mathrm{Pic}^0$ on all fibres $\\Rightarrow$ $\\exists s>0$, $M^s\\cong\\pi^*K$.",
   "attack": "points, products and quotient constructions over the $A_1$ cone and non-normal bases; none violates the conclusion while meeting all hypotheses",
   "proof_steps": "Step1 extension of K': GAP (needs S locally factorial); Hartogs on Y: GAP (needs Y normal/S2); Step2 Raynaud: OK (cited); torsion: OK; uniform s: GAP fillable; Grauert/base change: OK",
   "hypothesis_ledger": "flatness used for codim of $\\pi^{-1}(S\\setminus S')$ and base change; h^0=1 used for Raynaud; unstated: S locally factorial, Y normal",
   "cross_statement": "consistent with C35's use (smooth S, smooth Y)"},
  prover_note="Prove under extra hypotheses S smooth (or locally factorial) and Y normal; this is the case that is used."),
R(claim_id="C34", confidence=0.68, prover_hint="unclear",
  evidence=("I could not check Raynaud's dimension statement from the manuscript, so I took it as cited. The deduction 'discrete subgroup in a finite-type group => finite' is badly worded ('<M_b> is of finite type') but sound: the Zariski closure of $\\langle M_b\\rangle$ is a 0-dimensional closed subgroup of the finite-type $\\mathrm{Pic}^0(Y_b)$, hence finite. "
   "One gap: torsion is shown only for general $b$ in each component of $\\Delta$, so a single $s$ over $S'$ needs an argument. It can be filled: for each $s$ the triviality locus is closed by semicontinuity of $h^0(M^{\\pm s})$, and only countably many $s$ occur. The isomorphism $\\pi^*\\pi_*M^s\\to M^s$ over $S'$ is OK by Grauert, because $h^0(M^s_b)=1$ is constant and $S'$ is reduced."),
  passes={"restate": "for general $b\\in\\Delta$, $M_b$ torsion; uniform $s$ with $M^s_b$ trivial over $S'$; $\\pi^*\\pi_*M^s\\cong M^s$ there",
   "attack": "non-closed cyclic subgroups; varying torsion order along Delta: handled by closedness+Baire",
   "proof_steps": "Raynaud: OK(cited); discreteness: OK; finite-type=>finite: OK(wording); uniform s: GAP fillable; base change: OK",
   "hypothesis_ledger": "uses h^0=1 at general b in Delta (given), M in E_b (cond 1), M_b in Pic^0 (cond 2)",
   "cross_statement": "fine"},
  prover_note="Informal; standard argument once the uniform s is justified via closedness of the triviality locus."),
R(claim_id="C35", confidence=0.58, prover_hint="unclear",
  evidence=("Lemma 3.0.4 is applied fibrewise: $\\varphi_{ij}$ acts on a smooth fibre by translation by an $r$-torsion point. This is OK, and the theorem of the square also holds for complex tori. Condition 2 is OK because $\\exp(tv)$ connects $\\varphi_{ij}$ to the identity. "
   "$h^0=1$ on $B^{reg}$ is Remark 2.1.15 (l. 195), not 2.1.12 (wrong cross-reference only). Flatness over $B^{reg}$ follows from equidimensionality and miracle flatness (unstated). "
   "GAP: 'Since the codimension of the complement of $B^{reg}$ in $B$ is at least two, some multiple ... is actually the pullback of a line bundle on $U_{ij}$' extends a line bundle across the singular locus of a normal $B$. This needs local (analytic) $\\mathbb Q$-factoriality of $B$, or an argument through a local multisection or norm, and neither is given. "
   "I believe it is fillable, since $M^{s}$ is a line bundle on the smooth $X_{ij}$ and is locally pulled back, which can be pushed through a local multisection. Lemma 3.0.5 is algebraic and is applied to analytic germs, a second minor gap. A uniform $s$ over the finitely many pairs $ij$ is fine."),
  passes={"restate": "$\\exists s>0$: $\\varphi_{ij}^*L^s\\cong L^s$ on $X_{ij}$",
   "attack": "non-factorial normal B; multiple fibres over singular points (no local section)",
   "proof_steps": "L3.0.4 on fibres: OK; cond 2: OK; h^0=1: OK (ref 2.1.15); L3.0.5 over B^reg cap U: OK modulo analytic; extension across B^sing: GAP; triviality on small U_ij: OK",
   "hypothesis_ledger": "unstated: pi flat over B^reg; extension across codim-2 singular locus of B",
   "cross_statement": "consistent with C33 (smooth S used)"},
  prover_note="Informal; fill extension across B^sing via a local multisection/norm or Q-factoriality."),
R(claim_id="C36", confidence=0.74, prover_hint="unclear",
  evidence=("$H^2(O_B)=H^3(O_B)=0$ by Theorem 2.1.16 ($i=0$), so $H^2(O_B^\\times)\\cong H^3(B,\\mathbb Z)$, which is torsion because $H^3(B,\\mathbb Q)=0$ [SY22]. This is OK. $\\lambda_{ijk}$ is a pullback from $B$ because $\\pi_*O_X=O_B$: OK. "
   "Typos only: the composite $f_{ij}^{-1}\\circ\\varphi_{ij}^*f_{jk}^{-1}\\circ f_{ik}$ has mismatched domains as written, and 'L|_{U_{ijk}}' and the final '$L^s|_{\\pi^{-1}(U_{ij})}$' should read $L^{ss'}$ on $X_{ijk}$ and on $X_i$. "
   "Minor gap: a torsion sheaf class makes $\\lambda^{s'}$ a Čech coboundary only after refining the cover; this is standard."),
  passes={"restate": "after a power $s'$ the $f_{ij}$ can be corrected to a cocycle and $L^{ss'}|_{X_i}$ glue to $L^\\varphi$",
   "attack": "non-Leray cover; H^3(B,Z) torsion vs finite",
   "proof_steps": "lambda scalar: OK; 2-cocycle: OK; exp sequence: OK; torsion: OK; Cech coboundary: GAP (refine cover); gluing: OK",
   "hypothesis_ledger": "needs X hyperkähler for 2.1.16 (Theorem 3.0.1 states only holomorphic symplectic; B is the same base so fine)",
   "cross_statement": "fine"},
  prover_note="Informal; standard Čech/exponential-sequence argument."),
R(claim_id="C37", confidence=0.65, prover_hint="unclear",
  evidence=("The map is well defined. Choices of $f_{ij},\\mu_{ij},s,s'$ change $L^\\varphi$ only by $\\pi^*$ of a line bundle and by powers. $\\mathrm{Pic}(X)=NS(X)$ since $H^1(O_X)=0$. $\\eta\\mapsto\\eta$, because for $L=\\pi^*A$ one may take $f=\\mathrm{id}$. Additivity holds. "
   "GAP: Theorem 3.0.1 asserts an isomorphism (7), but the proof constructs only the map and never shows bijectivity. It is fillable: the inverse is the same construction for $-\\varphi$ on $X^\\varphi$, and both composites are the identity modulo $\\eta$ because the restrictions to every $X_i$ agree with powers of $L_i$. "
   "Step 3 typo: 'the class of $L^\\varphi$ in $NS_{\\mathbb Q}(X)$' should be $NS_{\\mathbb Q}(X^\\varphi)$. Relative ampleness and fibre-triviality are local over $B$, so OK."),
  passes={"restate": "$[L]\\mapsto[L^\\varphi]/(ss')$ well-defined $NS_\\mathbb Q(X)/\\eta\\to NS_\\mathbb Q(X^\\varphi)/\\eta$, preserving fibre-trivial and rel. ample classes",
   "attack": "dependence on s,s'; torsion in NS; eta",
   "proof_steps": "choice independence: OK; descends mod eta: OK (implicit); homomorphism: OK (implicit); bijective: GAP; Step 3: OK",
   "hypothesis_ledger": "uses $H^1(O_X)=0$ implicitly",
   "cross_statement": "isomorphism claim of Thm 3.0.1 not fully proved here"},
  prover_note="Informal; inverse via twisting by -phi."),
R(claim_id="C38", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="critical",
  category="Invalid inference", defect_location="proof of Theorem 3.0.7, (3) ⇒ (1), last sentence (l. 392)",
  exact_quote=Q39,
  evidence=("The list of conditions is missing in the manuscript, an OCR loss. The proof of (1)⇒(2) applies Theorem 3.0.1, which needs $\\varphi$ torsion, and concludes '$X^\\varphi$ is projective'. So (1) is '$\\varphi$ torsion' and (2) is '$X^\\varphi$ projective'. (3) is 'a rational (1,1)-class $\\alpha$ on $X^\\varphi$ with $q(\\alpha,\\eta)\\ne0$'. "
   "The step labelled (3)⇒(1) ends with 'By the implication (1) ⇒ (2), the manifold X^φ is projective as well', which is (2), not (1). The proved implications are therefore (1)⇒(2)⇒(3)⇒(2). Nothing yields (2)⇒(1) or (3)⇒(1), i.e. '$X^\\varphi$ projective ⇒ $\\varphi$ torsion'. "
   "Under the other labelling ((1)=projective, (2)=torsion) the (1)⇒(2) paragraph concludes 'projective' instead, so the cycle is broken under every reading. The defect sits in step C39. I also report it here because the equivalence as a whole is not established."),
  passes={"restate": "X projective HK, phi in Sha'; (1) phi torsion <=> (2) X^phi projective <=> (3) exists rational (1,1) alpha on X^phi, q(alpha,eta)!=0 (reconstructed)",
   "attack": "cycle-closure check of the implications",
   "proof_steps": "(1)=>(2): OK; (2)=>(3): OK; (3)=>(1): WRONG - concludes (2)",
   "hypothesis_ledger": "projectivity of X used for (1)=>(2) (relatively ample + projective base)",
   "cross_statement": "Theorem A(2) 'only if' rests on the missing implication"},
  alternate_readings=["(1)=torsion,(2)=projective: (3)=>(1) proves only (2)", "(1)=projective,(2)=torsion: (1)=>(2) proves only projective"],
  prover_hint="unclear", prover_note="Statement likely true (period argument: X^t projective iff t in a rational locus), but the paper never proves projective => torsion."),
R(claim_id="C39", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="critical",
  category="Invalid inference", defect_location="proof of Theorem 3.0.7, (3) ⇒ (1) (l. 392)",
  exact_quote=Q39,
  evidence=("The step is labelled (3)⇒(1) but proves: $X^{\\varphi-\\psi}$ is projective by [AR21, L5.15], and then $X^\\varphi=(X^{\\varphi-\\psi})^{\\psi}$ is projective by (1)⇒(2), since $\\psi$ is torsion. "
   "Its conclusion, '$X^\\varphi$ is projective', is condition (2). Condition (1), '$\\varphi$ torsion', is never derived. Note that $\\varphi-\\psi$ is only near 0, not torsion, so torsionness of $\\varphi$ does not follow either. "
   "The intermediate steps are OK. $\\psi$ exists: pick $\\chi\\in\\Sha^0$ with $r\\chi=r\\varphi$ (since $\\Sha^0$ is divisible), $\\tau$ torsion near $\\chi$ (Cor 2.2.8), and set $\\psi=(\\varphi-\\chi)+\\tau$. $X^{\\varphi-\\psi}$ is Kähler by openness. Transport by Theorem 3.0.1 is OK. "
   "A minor gap: Theorem 2.1.6 is cited for the possibly non-Kähler $X^\\varphi$."),
  passes={"restate": "(3) for X^phi => phi torsion",
   "attack": "what is actually concluded",
   "proof_steps": "psi choice: OK; Kähler: OK; 2.1.6 on X^phi: GAP; transport alpha: OK; AR21 5.15: OK(cited); final: WRONG (yields (2) not (1))",
   "hypothesis_ledger": "-", "cross_statement": "makes Theorem A(2) 'only if' unproved"},
  prover_hint="unclear", prover_note="Missing argument: show projective X^phi forces phi torsion, e.g. via the period of X^{phi-psi} lying in the rational locus."),
R(claim_id="C40", outcome="MISSING_HYPOTHESIS", error_detected=True, confidence=0.85, severity="critical",
  category="Missing hypothesis", defect_location="Theorem A (2), l. 37-40",
  exact_quote=Q40,
  missing_hypothesis="X projective (as in Theorem 3.0.7, l. 386)",
  stated_elsewhere="Only in Theorem 3.0.7 (l. 386). Theorem A (l. 37) assumes only 'irreducible hyper-kähler'. The reduction at l. 396 is for Kählerness (Cor 3.0.8) and does not transfer to projectivity.",
  counterexample=("A non-projective Kähler K3 surface X with $NS(X)=\\mathbb Z f$, $f^2=0$ (Kodaira; it exists by surjectivity of the period map) has an elliptic fibration $X\\to\\mathbb P^1$ (a Lagrangian fibration). "
   "Take $\\varphi=0\\in\\Sha'$, which is torsion. Then $X^0=X$ is not projective."),
  evidence=("Theorem A(2) as stated says that for every irreducible hyperkähler $X$ and $\\varphi\\in\\Sha'$, '$X^\\varphi$ projective <=> $\\varphi$ torsion'. With $\\varphi=0$ the 'if' direction fails whenever $X$ itself is not projective. "
   "Hypothesis check: X is compact, simply connected, Kähler, with $h^{2,0}=1$; $X\\to\\mathbb P^1$ has connected fibres; $0\\in\\Sha'$ trivially. X is not projective because NS contains no class of positive square. "
   "For non-projective X the correct statement is '$X^\\varphi$ projective <=> $\\varphi-\\psi_0$ torsion' for a projective twist $X^{\\psi_0}$, $\\psi_0\\in\\Sha^0$ (cf. l. 396). "
   "Independently, even for projective X the 'only if' direction is unproved (see C39)."),
  passes={"restate": "for all irreducible HK X with Lagrangian pi, for all phi in Sha': X^phi projective <=> phi torsion",
   "attack": "phi=0 on non-projective elliptic K3: fails",
   "proof_steps": "via Thm 3.0.7 which assumes X projective: hypothesis mismatch; (3)=>(1) WRONG (C39)",
   "hypothesis_ledger": "proof visibly uses projectivity of X (hypothesis of Thm 3.0.7; needed so a relatively ample class gives projectivity)",
   "cross_statement": "Theorem A (no projectivity) vs Theorem 3.0.7 (projective X)"},
  alternate_readings=["If 'irreducible hyperkähler' is read as projective (it is not: Def 1.1.1 only requires Kähler, and 'not necessarily projective' is used at l. 176), the counterexample disappears, but the 'only if' gap of C39 remains."],
  prover_hint="refute", prover_note="Witness: phi=0 on a non-projective elliptic K3 surface (NS = Z f, f^2=0)."),
]
out = os.path.join(A, "audit", "adversary_B05.json")
json.dump({"reviews": reviews}, open(out, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("wrote", out, len(reviews))
