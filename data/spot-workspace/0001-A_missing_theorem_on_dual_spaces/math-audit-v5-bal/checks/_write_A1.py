import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(AUD, "..", "paper.md"), encoding="utf-8").read()
R = []


def rev(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, checks=[], alternate_readings=[],
                new_claim_suggested=None)
    base.update(k)
    R.append(base)


rev(claim_id="C01", confidence=0.93, checks=["checks/C13_re_map.py"],
    evidence="Standard fact. The pairing of l.56, $\\psi(x)=\\varphi(x)-i\\varphi(ix)$, is complex linear: $\\psi(ix)=\\varphi(ix)+i\\varphi(x)=i\\psi(x)$; $\\mathrm{Re}\\,\\psi=\\varphi$; and $\\|\\psi\\|=\\|\\varphi\\|$ by rotating $x$ so that $\\psi(x)\\ge 0$. Weak* topologies agree since $\\mathrm{Im}\\,\\psi(x)=-\\varphi(ix)$. Script: identity residual 0; exact norm-attainment residual 3.6e-15 for $\\ell_1,\\ell_2,\\ell_\\infty$ norms on $\\mathbb C^n$.",
    passes={"restate": "X complex Banach: X^dagger (real dual of X_r) is real-linearly isometric and weak*-homeomorphic to X*; hence X^dagger carries isometric complex structure transported from X*.",
            "attack": "n=1; l1/l2/linf on C^n; sign of the inverse formula: all consistent.",
            "proof_steps": "cited [23, 1.1.6]: OK (standard Murray argument).",
            "hypothesis_ledger": "Completeness not needed for the isometry, only for 'Banach'.",
            "cross_statement": "Consistent with the l.56 pairing and with C13."},
    prover_hint="prove",
    prover_note="psi -> re o psi, inverse phi -> phi x - I*phi(I.x); norm by rotation (Mathlib: ContinuousLinearMap.extendToC / norm_extendTo).")

rev(claim_id="C12", confidence=0.88, checks=["checks/C12_mu_embedding.py"],
    evidence="$\\mu=((j_Y)^\\dagger)^{-1}\\circ j_{Y^*}$ composes the real isometric weak*-homeomorphism $j_{Y^*}:Y^{**}\\to((Y^*)_r)^\\dagger$ (C01 for $Y^*$) with the inverse of the adjoint of the isometric isomorphism $j_Y$, itself a weak*-homeomorphism. The 'exercise': $j_{Y^*}(i_Y(y))(\\psi)=\\mathrm{Re}\\,\\psi(y)=i_E(y)(\\mathrm{Re}\\,\\psi)=(j_Y)^\\dagger(i_E(y))(\\psi)$, so $\\mu(i_Y(y))=i_E(y)$. Finite-dimensional model check: max residual 1.3e-15.",
    passes={"restate": "Y complex Banach, E=Y_r: a real-linear isometric bijection mu: Y** -> E††, bicontinuous for sigma(Y**,Y*) and sigma(E††,E†), with mu(i_Y y)=i_E y.",
            "attack": "Y=C and C^n with several norms: holds.",
            "proof_steps": "Y* = E† via Re: OK (C13); Y** = ((Y*)_r)†: OK (C01 for Y*); (j_Y)† isometric weak* homeo: OK; exercise i_Y -> i_E: OK (verified above).",
            "hypothesis_ledger": "Only that Y is complex normed.",
            "cross_statement": "mu goes Y** -> E††. Remark 1 (C14) calls rho: E†† -> Y** 'the isometry mu' (direction slip there, not here); Lemma 3.2 proof correctly uses mu^{-1}=rho."},
    prover_hint="prove",
    prover_note="Compose the Re-isomorphism for Y* with the inverse adjoint of the Re-isomorphism for Y; the embedding identity is a one-line unfolding.")

rev(claim_id="C13", confidence=0.95, checks=["checks/C13_re_map.py"],
    evidence="Inverse: for $\\psi\\in Y^*$, $\\mathrm{Re}\\,\\psi(x)-i\\,\\mathrm{Re}\\,\\psi(ix)=\\mathrm{Re}\\,\\psi(x)+i\\,\\mathrm{Im}\\,\\psi(x)=\\psi(x)$; for $\\varphi\\in E^\\dagger$, $\\tilde\\varphi$ is complex linear and $\\mathrm{Re}\\,\\tilde\\varphi=\\varphi$. Norm: $\\|\\mathrm{Re}\\,\\psi\\|\\le\\|\\psi\\|$ trivially, $\\ge$ by rotating $x$. Script output: `max identity residual 0`; `max |Re psi(rotated x0)|/||x0|| - ||psi|| : 3.55e-15`. The sign in the inverse formula is correct.",
    passes={"restate": "For complex normed Y, j_Y: psi -> Re psi is a real-linear isometric bijection Y* -> (Y_r)†, inverse phi -> phi(.) - i phi(i.), weak* bicontinuous.",
            "attack": "dimension 1, l1/l2/linf norms, sign of inverse: all pass.",
            "proof_steps": "cited [23,1.1.6] OK; inverse formula OK; weak* homeomorphism 'clearly' OK (Im psi(x) = -Re psi(ix)).",
            "hypothesis_ledger": "Nothing beyond complex normed structure.",
            "cross_statement": "Agrees with the l.56 pairing and C01."},
    prover_hint="prove",
    prover_note="Mathlib: ContinuousLinearMap.extendToC / norm_extendTo give inverse and isometry.")

rev(claim_id="C14", outcome="PROOF_DEFECT", error_detected=True, confidence=0.7, severity="minor",
    category="Cross-statement inconsistency",
    defect_location="Remark 1 after Lemma 1.3 (l. 75), last sentence",
    exact_quote="By uniqueness this is the isometry \\( \\mu \\) in the proof",
    evidence="In the proof of Lemma 1.3 (l. 73), $\\mu=((j_Y)^\\dagger)^{-1}\\circ j_{Y^*}$ maps $Y^{**}\\to E^{\\dagger\\dagger}$ with $i_Y(y)\\mapsto i_E(y)$. The remark's $\\rho$ maps $E^{\\dagger\\dagger}\\to Y^{**}$ with $i_E(x)\\mapsto i_Y(x)$. So $\\rho=\\mu^{-1}$, not $\\mu$: the two maps have swapped domain and codomain. The proof of Lemma 3.2 (l. 118) states it correctly ('μ⁻¹ is the unique weak* continuous real linear extension ρ'). The mathematical content is right: the extension exists because $Y^{**}=((Y^*)_r)^\\dagger$ is a real dual space (adjoint of the pre-adjoint), it is unique by weak*-density of $i_E(E)$ (Goldstine), and $\\mu^{-1}$ is such an extension. Only the identification '$\\rho=\\mu$' is misstated. Repair: '$\\rho=\\mu^{-1}$'. Nothing downstream relies on the wrong direction.",
    passes={"restate": "The map E -> Y** (x -> i_Y x) has a unique weak*-continuous real-linear contractive extension rho: E†† -> Y**, rho(i_E x)=i_Y x, and rho = mu^{-1} (paper writes mu).",
            "attack": "Domains: mu: Y** -> E††, rho: E†† -> Y**; literal rho = mu is ill-typed.",
            "proof_steps": "existence of extension OK; uniqueness (Goldstine) OK; 'this is mu' WRONG direction (should be mu^{-1}), minor.",
            "hypothesis_ledger": "Nothing missing.",
            "cross_statement": "Contradicts the direction used in the Lemma 3.2 proof (l.118), which says mu^{-1}=rho; downstream uses take the correct direction, so no propagation."},
    alternate_readings=["'the isometry mu' read loosely as 'the isomorphism of Lemma 1.3, in whichever direction': then the remark is correct."],
    prover_hint="prove",
    prover_note="Prove rho = mu^{-1}: both weak*-continuous and agree on the weak*-dense i_E(E).")

rev(claim_id="C15", confidence=0.92,
    evidence="If $X$ is a complex (isometric) predual of $Y$, i.e. $X^*\\cong Y$ complex isometrically, then $(X_r)^\\dagger\\cong X^*$ real isometrically by C01/C13, so $(X_r)^\\dagger\\cong Y$ real isometrically: $X_r$ is a real isometric predual of $Y$ in the sense of l.13.",
    passes={"restate": "Complex Y with complex predual X implies X_r is a real predual of Y.",
            "attack": "Y=X=C: (C_r)† is R² with the Euclidean dual norm, isometric to C. OK.",
            "proof_steps": "(X_r)† = X* (OK, C13); X* = Y (hypothesis); composition OK.",
            "hypothesis_ledger": "predual = isometric predual (l.13).",
            "cross_statement": "Used in the Cor 4.4 proof; consistent."},
    prover_hint="prove",
    prover_note="Compose the Re-isometry (X_r)† = X* with the given X* = Y.")

rev(claim_id="C20", confidence=0.78,
    evidence="The mathematical content holds: $\\mu^{-1}=\\rho$ (Remark 1, correct direction here); $M_n(E)_r=M_n(F)$ isometrically by definition of the real operator space $E_r$; Lemma 1.3 at level $n$ gives $M_n(E)^{**}\\cong M_n(F)^{\\dagger\\dagger}$ fixing canonical images; with $M_n(E^{**})\\cong M_n(E)^{**}$ weak*-homeomorphically ([6, 1.4.11] and its real version) one gets an isometry $M_n(E^{**})\\to M_n(F^{\\dagger\\dagger})$ that is weak*-continuous and agrees with $\\rho_n^{-1}$ on the weak*-dense $M_n(i(E))$, hence equals $\\rho_n^{-1}$. GAP (fillable): 'By uniqueness' needs weak*-continuity of both maps, available from 1.4.11 but not said. Notational garble (not flagged as a mathematical error): the statement 'takes i_{F}(x) to i_{F††}(x) for x ∈ X' and l.116 'with i_{F}(x) mapping to i_{F††}(x)' should read 'takes i_E(x) to i_F(x) for x ∈ E'. Here i_{F††} would embed F†† into its own bidual, and X is undefined in the lemma. The proof at l.118 uses the correct pairing (i_F(x) with i_E(x)).",
    passes={"restate": "E complex operator space, F=E_r. The map mu of Lemma 1.3 is a real-linear complete isometry E** -> F††, a weak* homeomorphism, mapping i_E(x) to i_F(x).",
            "attack": "E=C: E** = C, F†† = C_r; holds. The literal statement 'i_F(x) -> i_{F††}(x)' is ill-typed; charitable reading adopted.",
            "proof_steps": "Lemma 1.3 OK; Remark 1 (mu^{-1}=rho) OK; M_n(E)_r=M_n(F) OK; level-n bidual iso OK; 1.4.11 identification OK; 'by uniqueness' GAP (needs weak*-continuity, available); conclusion OK.",
            "hypothesis_ledger": "Uses the real version of [6,1.4.11] (standing assumption via [9,4]).",
            "cross_statement": "Remark 1 (l.75) says rho=mu; this proof says mu^{-1}=rho, which is the correct one (see C14)."},
    alternate_readings=["Literal: maps i_F(x) to i_{F††}(x). Ill-typed; cannot be the intent.",
                        "Charitable: maps i_E(x) to i_F(x), x in E. True."],
    prover_hint="unclear",
    prover_note="Operator spaces are absent from Mathlib; informally: levelwise Lemma 1.3 plus weak*-density uniqueness.")

rev(claim_id="C32", confidence=0.9, checks=["checks/C12_mu_embedding.py"],
    evidence="With $Y\\cong X^\\dagger$ (via ν), $i_X:X\\to X^{\\dagger\\dagger}=Y^\\dagger$ is a real isometry, so $(i_X)^\\dagger:Y^{\\dagger\\dagger}\\to X^\\dagger=Y$ is weak*-continuous (an adjoint), contractive, and $(i_X)^\\dagger(i_Y(y))(x)=i_Y(y)(i_X x)=y(x)$, so it is a left inverse of $i_Y$ (a projection onto $i_Y(Y)\\cong Y$). Composing with μ from Lemma 1.3 (weak* homeomorphism, $\\mu(i_Y y)=i_{Y_r}y$) gives $q=(i_X)^\\dagger\\circ\\mu:Y^{**}\\to Y$, weak*-continuous, contractive, with $q(i_Y y)=y$. Model check residual 1.3e-15.",
    passes={"restate": "Y complex with real predual X (nu: Y = X†). P=(i_X)†: Y†† -> Y is a weak*-continuous real contraction with P o i_{Y_r} = id; q = P o mu: Y** -> Y has the same properties with respect to i_Y.",
            "attack": "Finite-dimensional Y: holds. Weak* continuity of q: mu is a sigma(Y**,Y*)/sigma(Y††,Y†) homeomorphism, P is sigma(Y††,Y†)/sigma(Y,X) continuous. OK.",
            "proof_steps": "existence of P OK; contraction OK; projection property OK; transport by mu OK (Lemma 1.3).",
            "hypothesis_ledger": "nu isometric onto (the predual is isometric, l.13).",
            "cross_statement": "Consistent with the Lemma 1.3 direction mu: Y** -> Y††."},
    prover_hint="prove",
    prover_note="Adjoint of the canonical isometry X -> X†† composed with Lemma 1.3; the projection identity follows by unfolding.")

rev(claim_id="C46", confidence=0.82,
    evidence="(i)⇒(iii): A is a complex C*-algebra and A** is a complex von Neumann algebra. Lemma 3.2 (E=A, F=A_r) gives a real-linear complete isometry and weak* homeomorphism A**≅A†† fixing canonical images. Unitality: if A is unital, 1↦1 by the embedding property. If not, the unit of A** (resp. A††) is the weak* limit of a bounded approximate identity of A (the same net in both), and weak* continuity sends one limit to the other, so the paper's 'easy to see' can be filled in. A unital surjective complete isometry between (real) C*-algebras is a *-isomorphism (real Kadison–Banach–Stone, [34, Thm 4.4]). Hence A†† is real *-isomorphic to A**. No defect.",
    passes={"restate": "If the real C*-algebra A is (the real algebra underlying) a complex C*-algebra, then A†† (Arens product) is real *-isomorphic to a complex vN algebra, namely A**.",
            "attack": "A=C as a real C*-algebra: A†† = C = A**; holds. Non-unital A: handled by an approximate identity.",
            "proof_steps": "A** vN OK; Lemma 3.2 complete isometry OK; unital GAP (fillable via approximate unit + weak* continuity); [34,4.4] applied to a unital surjective complete isometry OK.",
            "hypothesis_ledger": "Lemma 3.2 needs E a complex operator space: A complex C*-algebra, OK. KBS needs unital + surjective + (complete) isometry: all available.",
            "cross_statement": "Uses Lemma 3.2 (C20) only through its true content; no dependence on the garbled embedding notation."},
    prover_hint="unclear",
    prover_note="C*-algebra biduals and Kadison–Banach–Stone are not in Mathlib; informally sound.")

for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper, r["claim_id"]
with open(os.path.join(AUD, "audit", "adversary_A1.json"), "w", encoding="utf-8") as f:
    json.dump({"reviews": R}, f, ensure_ascii=False, indent=1)
print("ok", len(R))
