import json
paper = open('../paper.md', encoding='utf-8').read()
q47 = "a_{ij} = 1 - ⟨u_i, u_j⟩ / (⟨c, u_i⟩⟨c, u_j⟩), i ≠ j"
assert q47 in paper
ev47 = (
    "Expanding the claimed Gram identity with $c^\\dagger c=1$, $c^\\dagger u_j=\\langle c,u_j\\rangle$, "
    "$(u_i/\\langle c,u_i\\rangle)^\\dagger c=\\overline{\\langle c,u_i\\rangle}/\\overline{\\langle c,u_i\\rangle}=1$ gives "
    "$(c-u_i/\\langle c,u_i\\rangle)^\\dagger(c-u_j/\\langle c,u_j\\rangle) = -1+\\langle u_i,u_j\\rangle/(\\overline{\\langle c,u_i\\rangle}\\,\\langle c,u_j\\rangle)$. "
    "So the identity $-a_{ij}=\\dots$ holds only if $a_{ij}=1-\\langle u_i,u_j\\rangle/(\\overline{\\langle c,u_i\\rangle}\\langle c,u_j\\rangle)$; "
    "the paper's denominator $\\langle c,u_i\\rangle\\langle c,u_j\\rangle$ omits the conjugate. "
    "With the paper's formula $A$ is in general not Hermitian "
    "($\\overline{a_{ij}}=1-\\langle u_j,u_i\\rangle/(\\overline{\\langle c,u_i\\rangle}\\,\\overline{\\langle c,u_j\\rangle})\\ne a_{ji}$), "
    "so 'ϑ_C(G)I − A is Hermitian PSD' does not follow as written. "
    "Witness (checks/C47_conjugate.py): Lovász umbrella for $C_5$ (non-adjacent orthogonal, "
    "$\\max_i 1/|\\langle c,u_i\\rangle|^2=\\sqrt5$, hence an optimal complex representation) with random phases "
    "$u_i\\mapsto e^{i\\theta_i}u_i$ (still optimal). Output:\n"
    "```\ntheta(C5)= 2.23606797749979 sqrt5= 2.23606797749979\n"
    "paper formula : ||A-A^H||= 2.757941051360002  max|-a_ij - w_i^H w_j|= 2.5579607153623627\n"
    "with conjugate : ||A-A^H||= 0.0  max|-a_ij - w_i^H w_j|= 3.1e-16\n"
    "  lambda_max= 2.2360679774997902\n```\n"
    "Repair is local: insert the conjugate, or first normalise phases so every $\\langle c,u_i\\rangle>0$ "
    "(allowed, since phases preserve orthogonality and $|\\langle c,u_i\\rangle|$); the paper does neither. "
    "The diagonal identity is correct. Theorem 5 itself remains true."
)
R = []
R.append(dict(
    claim_id="C46", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None,
    category=None, defect_location=None, exact_quote=None,
    evidence=("Statement is Lovász [19] Thm 3 transcribed to $\\mathbb C$ with the paper's convention "
              "(non-adjacent ⇒ orthogonal), which is also Lovász's convention, so constraint (7) is the right one. "
              "Converse direction (l. 471–484) checked: $\\lambda\\ge1>0$ since the diagonal is 1; a unit $c$ orthogonal to all "
              "$x_i$ exists in a larger space (Definition 5 leaves the dimension free); "
              "$u_i^\\dagger u_i=(1+\\lambda-1)/\\lambda=1$, $u_i^\\dagger u_j=(1-a_{ij})/\\lambda=0$ off edges; "
              "$|\\langle c,u_i\\rangle|^2=1/\\lambda$. Hence $\\vartheta_C\\le\\lambda_{\\max}(A)$ for every feasible $A$, and the "
              "forward construction (once corrected) attains $\\le\\vartheta_C$, so the minimum is attained. "
              "The forward-direction defect (missing conjugate) is reported on C47."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C47_conjugate.py"],
    passes=dict(
        restate="For finite simple G on [n]: ϑ_C(G) = min{λ_max(A): A Hermitian, a_ii=1, a_ij=1 for distinct non-adjacent i,j}; min attained.",
        attack="C5 umbrella: corrected A gives λ_max=√5=ϑ; no counterexample; statement is the standard Lovász Thm 3.",
        proof_steps="forward construction (C47): WRONG as written (missing conjugate), fixable; Gram => PSD: OK after fix; converse factorisation: OK; c ⊥ x_i: OK (dimension free); unit norm/orthogonality: OK; λ=1/|⟨c,u_i⟩|²: OK.",
        hypothesis_ledger="Uses existence of an optimal (c,φ) (Definition 5 writes min; standard). Notation slip: proof introduces φ but uses u_i (= φ(i)).",
        cross_statement="Convention consistent with Definitions 4/5 and with [19]."),
    alternate_readings=[], prover_hint="prove",
    prover_note="Gram factorisation of λI−A both ways; use a_ij = 1 − ⟨u_i,u_j⟩/(conj⟨c,u_i⟩⟨c,u_j⟩).",
    new_claim_suggested=None))
R.append(dict(
    claim_id="C47", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="minor",
    category="Algebraic manipulation",
    defect_location="proof of Theorem 5, definition of a_ij and the Gram identity (l. 461–469)",
    exact_quote=q47, evidence=ev47, missing_hypothesis=None, stated_elsewhere=None,
    counterexample="C5, Lovász umbrella in C^3 with u_i multiplied by random phases e^{iθ_i}: the paper's A has ||A−A^H||≈2.76 and −a_ij ≠ (c−u_i/⟨c,u_i⟩)†(c−u_j/⟨c,u_j⟩).",
    checks=["checks/C47_conjugate.py"],
    passes=dict(
        restate="For optimal (c,u_i): with a_ij as defined, A is Hermitian, −a_ij = w_i†w_j with w_i=c−u_i/⟨c,u_i⟩, ϑ−a_ii = w_i†w_i + (ϑ−1/|⟨c,u_i⟩|²), so ϑI−A is PSD.",
        attack="Phase-rotated optimal representation breaks Hermiticity and the off-diagonal identity (script).",
        proof_steps="off-diagonal identity: WRONG (needs conj⟨c,u_i⟩); diagonal identity: OK; 'Hermitian PSD': does not follow as written, OK after fix.",
        hypothesis_ledger="Silently needs ⟨c,u_i⟩ real (or a conjugate in the formula); not stated. ⟨c,u_i⟩≠0 holds since ϑ finite.",
        cross_statement="The paper says (l. 453) it differs from [19] only by using conjugate transposes; this is exactly where the conjugate is dropped."),
    alternate_readings=["If the reader assumes WLOG ⟨c,u_i⟩>0 (phase normalisation), the formula is correct; the paper does not state this normalisation."],
    prover_hint="refute",
    prover_note="Literal identity fails for the C5 umbrella with phases; the corrected version (conjugate in the denominator) is provable by direct expansion.",
    new_claim_suggested=None))
R.append(dict(
    claim_id="C48", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None,
    category=None, defect_location=None, exact_quote=None,
    evidence=("$\\mathrm{Tr}\\,BJ=\\sum_{ij}b_{ij}$. $\\mathrm{Tr}\\,AB=\\sum_{ij}a_{ij}b_{ji}$; on non-edges $a_{ij}=1$, on edges "
              "$b_{ji}=0$ (edge set symmetric), so $\\mathrm{Tr}\\,AB=\\sum b_{ji}=\\mathrm{Tr}\\,BJ$; the paper's middle term "
              "$\\sum a_{ij}b_{ij}$ equals the same quantity, so the chain is correct (the middle equality is not the generic "
              "formula for Tr AB but holds under the constraints). $\\mathrm{Tr}(\\vartheta I-A)B\\ge0$ for PSD factors is correct; "
              "the eigen-expansion needs the $e_i$ orthonormal (the paper says 'mutually orthogonal'), a trivial gap. "
              "Existence of A with $\\lambda_{\\max}=\\vartheta_C$ comes from Theorem 5 (C46), which holds."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
    passes=dict(
        restate="For every Hermitian PSD B with b_ij=0 on edges and Tr B=1: Tr BJ ≤ ϑ_C(G).",
        attack="Weak duality; no counterexample possible given Theorem 5.",
        proof_steps="Tr BJ = Σ a_ij b_ij: OK; = Tr AB: OK given constraints; ϑ−Tr BJ = Tr(ϑI−A)B: OK (Tr B=1); ≥0: OK (eigenvectors must be normalised, minor GAP).",
        hypothesis_ledger="Tr B=1 used in step 23; edge zeros in step 22; PSD in step 25.",
        cross_statement="Depends on C46 attainment; consistent."),
    alternate_readings=[], prover_hint="prove",
    prover_note="Tr(PQ) ≥ 0 for PSD P,Q plus the entrywise identity Tr AB = Tr BJ.",
    new_claim_suggested=None))
R.append(dict(
    claim_id="C49", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None,
    category=None, defect_location=None, exact_quote=None,
    evidence=("ϑ_R ≥ ϑ_C: real (φ,c) are complex-feasible with the same objective. ϑ_C ≥ max over Hermitian B of Tr BJ (Lemma 5) "
              "≥ max over real symmetric B of Tr BJ = ϑ_R ([19] Thm 4, whose constraints — b_ij=0 on adjacent pairs, with "
              "non-adjacent ⇒ orthogonal — match the paper's convention). Hence equality. The only defect on the route is the "
              "missing conjugate in Theorem 5's forward construction (C47), which is locally repairable and does not affect the conclusion."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C47_conjugate.py"],
    passes=dict(
        restate="For every finite simple G, ϑ_C(G) = ϑ_R(G) (Definition 5 over C vs over R).",
        attack="C5: both equal √5 (script). Known fact; no counterexample.",
        proof_steps="real ⊂ complex: OK; Lemma 5: OK; restriction of max: OK; Lovász Thm 4: OK (correctly cited); closing remark l. 516: OK.",
        hypothesis_ledger="Relies on attainment of minima/maxima (standard).",
        cross_statement="Inherits C47's fixable defect through C46/C48."),
    alternate_readings=[], prover_hint="prove",
    prover_note="Sandwich: ϑ_R ≥ ϑ_C ≥ max Tr BJ ≥ ϑ_R via Lovász's Theorem 4.",
    new_claim_suggested=None))
json.dump({"reviews": R}, open('audit/adversary_A7.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("ok")
