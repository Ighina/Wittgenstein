import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf-8').read()


def R(cid, outcome, err, conf, prover, note, restate, attack, steps, ledger, cross, evidence,
      sev=None, cat=None, loc=None, quote=None, checks=None, alt=None, cex=None, newc=None):
    if quote:
        assert quote in paper, cid
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev,
                category=cat, defect_location=loc, exact_quote=quote, evidence=evidence,
                missing_hypothesis=None, stated_elsewhere=None, counterexample=cex,
                checks=checks or [],
                passes=dict(restate=restate, attack=attack, proof_steps=steps,
                            hypothesis_ledger=ledger, cross_statement=cross),
                alternate_readings=alt or [], prover_hint=prover, prover_note=note,
                new_claim_suggested=newc)


rv = []
rv.append(R(
    "C41", "NO_DEFECT_FOUND", False, 0.75, "prove",
    "Reduce to projective X via psi in Sha^0; torsion of Sha' dense (divisibility of Sha^0 + Cor 2.2.8); torsion twists projective (Thm 3.0.7 (1)=>(2)); Kodaira-Spencer openness.",
    "For a Lagrangian fibration on an (irreducible) hyperkähler X, K := {φ ∈ Ш' : X^φ Kähler} is open and dense in Ш' = {φ : Nφ ∈ Ш^0 for some N>0}.",
    "Lead 'Cor 2.2.8 is only for Ш^0': Ш' is a union of cosets φ+Ш^0 with Nφ ∈ Ш^0. Ш^0 is a quotient of ℂ, hence divisible, so Nφ = Nψ' with ψ' ∈ Ш^0 and φ−ψ' is N-torsion; translating the dense torsion of Ш^0 (Cor 2.2.8) by this torsion point gives dense torsion in every coset. Density survives the isogeny since torsion of ℂ^k/Λ is ℚΛ/Λ and ℚΛ1 = ℚΛ2.",
    "Reduction to projective X^ψ, ψ ∈ Ш^0 (Huy99 Thm 3.5 as in Cor 2.1.14; Ш'(X^ψ) = Ш'(X)): OK | torsion twists projective by Thm 3.0.7 (1)⇒(2), which uses only Thm 3.0.1 (no circularity): OK | torsion dense in Ш': GAP (needs divisibility of Ш^0; standard) | openness: Kähler is open in smooth proper families (Kodaira–Spencer), cosets of Ш^0 parametrise ST families: OK.",
    "Irreducible hyperkähler used for Cor 2.1.14/Huy99 and Thm 3.0.7. No unused hypothesis.",
    "Consistent with Theorem A(1) and Cor 2.2.8. Thm 3.0.7 (3)⇒(1) uses openness of Kählerness near 0, not Cor 3.0.8, so no circularity.",
    "No defect. Only an unstated standard remark: every coset of Ш^0 inside Ш' contains a torsion point because Ш^0 ≅ ℂ/(f.g. subgroup) is divisible."))
rv.append(R(
    "C42", "NO_DEFECT_FOUND", False, 0.6, "unclear",
    "Cited result [Per17, Thm 1.14]; not formalisable; only hypothesis-match check possible.",
    "A compact holomorphic symplectic b2-manifold (h^{2,0}+h^{1,1}+h^{0,2}=b_2) which is a limit of irreducible hyperkähler manifolds is bimeromorphic to an irreducible hyperkähler manifold, hence of Fujiki class C.",
    "Only consistency checks possible: IHS manifolds are Kähler, so 'in particular Fujiki class C' follows. The paper does not apply Thm 4.1.2 as a black box (it reuses Perego's ideas), so a hypothesis mismatch would not propagate.",
    "No proof (cited).",
    "b2-condition and limit-of-IHS hypotheses as cited; cannot compare with Per17's text from the manuscript.",
    "Lemma 4.6.1 re-runs part of Per17 Lemma 2.6 rather than citing Thm 4.1.2.",
    "Cited theorem; consistent with Conjecture 1 and Definition 4.1.1. No defect detectable from the manuscript."))
q43 = "two points (X, g) and (X′, g′) of M^0_Λ have the same periods if and only if there exists a bimeromorphism f : X → X′ such that the pullback map f^∗ : H^2(X′) → H^2(X) coincides with g^{-1} ∘ g."
rv.append(R(
    "C43", "COUNTEREXAMPLE", True, 0.8, "refute",
    "K3 S with a smooth (-2)-curve C: (S,g) and (S,g∘s_C) lie in one component with equal periods, but no bimeromorphism (= automorphism) of S has f^*=s_C since s_C[C]=-[C] is not effective.",
    "(1) Per(M_Λ) ⊂ Ω_Λ; (2) Per is a local biholomorphism; (3) on a component M^0_Λ, Per is surjective, and (X,g),(X',g') have the same period iff there is a bimeromorphism f: X⇢X' with f^* = g^{-1}∘g' (reading the printed 'g^{-1} ∘ g' as the only well-typed map H^2(X')→H^2(X)).",
    "(1),(2) standard (Ω_ℂ is a typo for Ω_Λ). (3) '⇐' true: f^* is a Hodge isometry, so g'(H^{2,0}(X')) = g(H^{2,0}(X)). (3) '⇒' with the pullback condition is false: Verbitsky–Huybrechts–Markman Global Torelli gives only that equal-period points of one component are inseparable, hence X, X' bimeromorphic; g^{-1}g' is induced by a correspondence Z+ΣY_i, not necessarily by a bimeromorphism. Witness: S a K3 surface (2-dim hyperkähler) with a smooth rational curve C, marking g, g' := g∘s_C, s_C(v) = v + q(v,C)C. s_C ∈ O^+ (fixes a positive 3-plane pointwise) = Mon^2, so (S,g),(S,g') lie in the same component — the classical non-separated pair. q(σ,C)=0 so s_C fixes σ: same period. A bimeromorphic self-map of a minimal surface is an automorphism; f^* maps effective classes to effective classes, but s_C[C] = −[C].",
    "Statement only (cited). The defect is in the formulation of the cited Global Torelli.",
    "Same-component hypothesis of (3) is satisfied by the witness.",
    "Lemma 4.3.6 uses only 'same period ⇒ bimeromorphic' (true). Prop 4.5.2 ('This birational isomorphism preserves the class η, hence commutes with Lagrangian fibrations') appears to rely on f^* = g^{-1}∘g', i.e. on the false strengthening; that step needs a separate argument (Markman: f^* differs from g^{-1}g' by reflections in prime exceptional classes, which fix η only if those are ⊥ η). Route to the claim for Prop 4.5.2.",
    "Counterexample to the '⇒' direction of Theorem 4.3.4(3) with the pullback condition $f^*=g^{-1}\\circ g'$: K3 surface $S$ with a $(-2)$-curve $C$, markings $g$ and $g\\circ s_C$. Same component ($s_C\\in O^+=\\mathrm{Mon}^2$), same period ($s_C\\sigma=\\sigma$), but $s_C[C]=-[C]$ is not effective, so no automorphism/bimeromorphism realises it. Script `checks/C43_K3_reflection.py` on $U^3\\oplus\\langle-2\\rangle$: `q(sigma)=0j q(sigma,sbar)=(4+0j)`, `s_C(sigma)==sigma: True`, `s_C(C)= [0. 0. 0. 0. 0. 0. -1.]`, positive 3-plane fixed (Gram 2·I), `isometry: True`. Correct form: equal periods in one component ⇒ inseparable ⇒ bimeromorphic. Also printed $g^{-1}\\circ g$ is ill-typed (should be $g^{-1}\\circ g'$) and Ω_ℂ should be Ω_Λ (typos).",
    sev="minor", cat="Counterexample", loc="Theorem 4.3.4(3), statement (l. 454)", quote=q43,
    checks=["checks/C43_K3_reflection.py"],
    alt=["Literal 'g^{-1} ∘ g' = id: ill-typed unless X = X'; then it says equal period ⇒ ∃ f with f^* = id, false by the same K3 witness.",
         "Charitable 'g^{-1} ∘ g'': '⇒' false (witness), '⇐' true.",
         "Weak reading 'equal period ⇒ bimeromorphic' (all Lemma 4.3.6 needs): true."],
    cex="K3 surface S with smooth rational curve C; (S,g) vs (S,g∘s_C), s_C the reflection in [C]."))
rv.append(R(
    "C44", "NO_DEFECT_FOUND", False, 0.9, "prove",
    "Expand bilinearly: q(σ+tη)=q(σ)+2t q(σ,η)+t^2 q(η)=0 and q(σ+tη, σ̄+t̄η)=q(σ,σ̄)>0 using q(η)=0, q(σ,η)=0.",
    "For all t ∈ ℂ, [σ+tη] ∈ Ω_Λ: q(σ+tη)=0 and q(σ+tη, conj(σ+tη))>0, given q(σ)=0, q(σ,σ̄)>0, q(η)=0 and η a real (1,1)-class, so q(σ,η)=q(σ̄,η)=0.",
    "Symbolic Gram-matrix check: both identities hold for all t. Dropping q(σ,η)=0 breaks it (q = 2c·t), but that orthogonality holds since H^{2,0} ⊥ H^{1,1} under BBF; q(η)=0 since η is pulled back from the base of a Lagrangian fibration.",
    "q(σ+tη)=0: OK | q(σ+tη, σ̄+t̄η)=q(σ,σ̄): OK | [AR21, Prop 3.10] Per_ST is an isomorphism onto the line: cited, consistent with Def 2.2.3 (σ+tπ^*α holomorphic on X_t, [π^*α] ∝ η).",
    "Implicit facts q(η)=0 and q(σ,η)=0 are standard and true.",
    "Consistent with Theorem 4.3.4(1) and Def 2.2.3.",
    "Script `checks/C44_period_line.py`: `q(s+t eta)= 0`, `q(s+t eta, conj)= 2*k  vs q(s,sbar)= 2*k`; without q(σ,η)=0: `2*c*x + 2*I*c*y`.",
    checks=["checks/C44_period_line.py"]))
rv.append(R(
    "C45", "NO_DEFECT_FOUND", False, 0.6, "unclear",
    "Surjectivity of Per on the component of a Kähler twist gives Y_0; lift the period line through Per near Y_0 (local Torelli), possibly after shrinking 𝔻; equal period ⇒ bimeromorphic.",
    "Given the ST family 𝒳→𝔻 with U = {t : X_t Kähler}, 0 ∈ U, there is 𝒴→𝔻 with every Y_t hyperkähler and X_t bimeromorphic to Y_t for t ∈ U.",
    "No counterexample. The hypothesis '0 ∈ U' (from Prop 4.0.1) makes X_0 itself Kähler, which would make Prop 4.0.1 nearly trivial; probably 0 ∈ closure(U) is intended — an oddity of Prop 4.0.1's statement, not of this lemma's logic.",
    "Y_0 with period Per(X_0) from Global Torelli surjectivity on the component of a Kähler twist: OK (Per(X_0) ∈ Ω_Λ by C44) | 'biholomorphism near Y_0 (Theorem B(2))': wrong reference (Theorem B is about H^0(Ω^2), H^1); meant Thm 4.3.4(2) | 'Hence a family 𝒴→𝔻': GAP — a local biholomorphism near Y_0 lifts the period curve only over a neighbourhood of 0; extending over all of 𝔻 needs shrinking 𝔻 (harmless downstream) or path-lifting for the non-Hausdorff étale Per (true via Verbitsky's Hausdorff reduction ≅ Ω_Λ, not given) | X_t, Y_t in the same component of M_Λ for every t ∈ U: GAP — different connected components of U are joined only through non-Kähler fibres | equal periods ⇒ bimeromorphic (true half of Thm 4.3.4(3)): OK.",
    "0 ∈ U gives the Kähler reference point; hyperkählerness of Kähler twists (Theorem B) used implicitly.",
    "Uses only the correct half of Thm 4.3.4(3) (see C43 for the overstated half).",
    "Gaps (lift over all of 𝔻; same component for all t ∈ U) are fillable by shrinking 𝔻 / working near 0, so not reported as a defect. Misreference 'Theorem B(2)' should be 'Theorem 4.3.4(2)'."))
rv.append(R(
    "C46", "NO_DEFECT_FOUND", False, 0.88, "prove",
    "BBF-dual of a curve class lies in NS_Q ⊂ η^⊥, so π^*h·C=0; projection formula h·π_*C=0; h ample ⇒ π(C) is a point.",
    "If NS(X) ⊂ η^⊥ (η = π^*h, h ample), every irreducible curve C ⊂ X lies in a fibre of π.",
    "η ∈ NS(X) with q(η)=0, so the hypothesis is consistent; it forces X non-projective (an ample a has q(a,η)>0), matching the use in Prop 4.4.2.",
    "BBF-dual c of [C] is a rational (1,1)-class: OK | η·C = q(η,c) = 0: OK | projection formula: OK | h ample and π_*C = deg·[π(C)] effective ⇒ π_*C = 0 ⇒ π(C) a point: OK.",
    "NS ⊂ η^⊥ used in step 2; ampleness of h in step 4.",
    "Consistent with uses in Prop 4.4.2 (rational curves avoid X° since smooth fibres are tori) and Lemma 4.6.1.",
    "All steps correct."))
rv.append(R(
    "C47", "NO_DEFECT_FOUND", False, 0.65, "unclear",
    "Statement truncated ('Then the following holds.' with no items); reconstruct as: f iso from X° onto Y∖N, and Y has a Lagrangian fibration p: Y→B' extending π on X°, B' birational to B.",
    "Reconstructed (items missing in manuscript): for bimeromorphic hyperkähler X⇢Y with X Lagrangian-fibred and NS(X) ⊂ η^⊥: (a) f is defined on X° and maps it isomorphically onto Y∖N; (b) Y carries a Lagrangian fibration p: Y→B' extending Y∖N ≅ X° → B°, with B' birational to B.",
    "No counterexample: the hypotheses force X non-projective, and Y is non-projective since a Kähler Moishezon manifold is projective. Steps printed out of order (Step 2 before 'Proof. Step 1') — presentation only.",
    "Step 1 (C48, C49): OK modulo the [HM07] GAP | q^{-1}(Y∖N) = p^{-1}(X°) (a z ∈ p^{-1}(X°) with q(z) ∈ N would force p(q^{-1}q(z)) ⊂ π^{-1}Δ ∋ p(z)), so f^{-1}|: Y∖N → X° is proper, étale (σ pulls back to σ) and bimeromorphic ⇒ isomorphism: OK | Step 2: Lagrangian torus in Y: OK; Y non-projective: OK; GLR13 gives a holomorphic Lagrangian fibration p having that torus as a fibre: OK; p agrees with π on Y∖N: GAP (follows from the n-dimensional unobstructed deformation space of a Lagrangian torus; not argued); B' birational to B: OK.",
    "NS(X) ⊂ η^⊥ used via Lemma 4.4.1 and for non-projectivity; Kählerness of X used for non-projectivity of Y.",
    "Consistent with Cor 4.4.3 (very general t ∈ U where NS(X_t) ⊂ η^⊥).",
    "The truncated statement is a manuscript/extraction defect, not a mathematical error. [HM07] is a result about projective varieties applied to non-projective manifolds, but this is fillable by taking Z→Y a composition of smooth-centre blow-ups (Hironaka), whose fibres are rationally chain connected. That p agrees with π on Y∖N ('extends') is asserted without argument but is standard."))
rv.append(R(
    "C48", "NO_DEFECT_FOUND", False, 0.7, "unclear",
    "Each q-fibre is a connected chain of rational curves; each curve is p-contracted or lands in π^{-1}(Δ) (no rational curves through X°); connectedness propagates; so p∘q^{-1} is single-valued on Y∖N.",
    "For y ∈ Y, q^{-1}(y) ⊂ Z is rationally chain connected; each rational curve in it is p-contracted or has image in π^{-1}(Δ); with N := q(p^{-1}(π^{-1}Δ)): p(q^{-1}(N)) = π^{-1}(Δ), p(q^{-1}(Y∖N)) = X°, q-fibres over Y∖N are p-contracted, and f^{-1} is defined on Y∖N with image in X°.",
    "Mixed chains: a contracted component maps to a point on an adjacent component's image, so a fibre containing one non-contracted curve maps into π^{-1}(Δ); a fibre with all components contracted maps to one point. Both set equalities verified; N is closed since q is proper.",
    "q^{-1}(y) RCC by [HM07]: GAP — HM07 is for (quasi-)projective varieties and Y is non-projective; fillable by choosing Z→Y as smooth-centre blow-ups | no rational curves through X° (Lemma 4.4.1 + smooth fibres are tori): OK | propagation by chain connectedness: OK | p(q^{-1}(N)) = π^{-1}(Δ), p(q^{-1}(Y∖N)) = X°: OK | contracted fibres ⇒ f^{-1} holomorphic on Y∖N: OK (rigidity, Y normal).",
    "Uses NS(X) ⊂ η^⊥ only through Lemma 4.4.1.",
    "'q^{-1}(y) ⊂ Y' should read '⊂ Z' (typo). Consistent with C46 and C49.",
    "No defect beyond the [HM07] applicability gap (fillable) and the Y/Z typo."))
json.dump({"reviews": rv}, open(os.path.join(AUD, 'audit', 'adversary_B06.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('ok', len(rv))
