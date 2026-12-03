import json, os
AUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf-8').read()


def R(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.7, severity=None, category=None,
                defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=[], passes={}, alternate_readings=[], prover_hint="unclear",
                prover_note="", new_claim_suggested=None)
    base.update(k)
    return base


reviews = []
reviews.append(R(claim_id="C49", confidence=0.78, prover_hint="prove",
  prover_note="informal: (f^{-1})^*σ_X=σ_Y nondegenerate ⇒ d(f^{-1}) injective ⇒ local biholomorphism; bimeromorphic ⇒ injective; surjective by p(q^{-1}(Y∖N))=X°.",
  evidence="The inference '0-dimensional fibres ⇒ isomorphism' is not valid on its own, but the premise gives more: on $Y\\setminus N$, $\\sigma_Y(u,v)=\\sigma_X(d\\phi\\,u,d\\phi\\,v)$ with $\\phi=f^{-1}$, so $\\ker d\\phi\\subset\\ker\\sigma_Y=0$ and $\\phi$ is a local biholomorphism (equal dimensions). A local biholomorphism that is bimeromorphic is injective (two preimages of one point would give two preimages on an open set, contradicting injectivity off a proper analytic subset), hence an open embedding; surjectivity onto $X^\\circ$ follows from $p(q^{-1}(Y\\setminus N))=X^\\circ$ established just before (C48). $(f^{-1})^*\\sigma_X=\\sigma_Y$ only needs scaling since $H^{2,0}$ is one-dimensional and bimeromorphic maps of HK manifolds identify $H^{2,0}$. GAP (fillable), not a defect.",
  passes={"restate": "φ=f^{-1}|_{Y∖N}: Y∖N→X° holomorphic, φ^*σ_X=σ_Y, both nondegenerate ⇒ φ biholomorphic onto X°.",
          "attack": "Quasi-finite non-injective maps (étale covers) excluded by bimeromorphy; non-surjective open embeddings excluded by p(q^{-1}(Y∖N))=X°.",
          "proof_steps": "choose σ's: OK; nondegenerate ⇒ 0-dim fibres: OK (in fact étale); 0-dim fibres ⇒ iso: GAP (needs ZMT or étale+degree-1 argument); f|_{X°} iso: OK.",
          "hypothesis_ledger": "Uses X,Y HK (H^{2,0}=ℂσ) and Step 1 output (C48). Nothing unstated beyond standard facts.",
          "cross_statement": "Typo in C48 text 'q^{-1}(y) ⊂ Y' should be ⊂ Z; harmless. Prop 4.4.2's statement is truncated (OCR); proof consistent with the expected statement."}))
reviews.append(R(claim_id="C50", confidence=0.72, prover_hint="prove",
  prover_note="informal: NS(X_t)⊄η^⊥ only for countably many t (t=-q(a,σ)/q(a,η), a∈H²(ℚ)); then apply Prop 4.4.2 to X_t ⇢ Y_t.",
  evidence="The step 'By Theorem 3.0.7 for very general $t\\in U$, $NS(X_t)\\subset\\eta^\\perp$' is better seen directly: the period of $X_t$ is $[\\sigma+t\\eta]$ (4.3.5) and a rational class $a$ is of type (1,1) on $X_t$ iff $q(a,\\sigma)+t\\,q(a,\\eta)=0$; if $q(a,\\eta)\\neq0$ this pins $t$, so the exceptional $t$ form a countable set. Theorem 3.0.7 is stated for projective $X$ and $\\varphi\\in Ш'$ and its list is truncated in the manuscript, so the citation is loose but the claim holds. Prop 4.4.2 needs $X_t$, $Y_t$ hyperkähler: $X_t$ Kähler for $t\\in U$, $Y_t$ HK by Lemma 4.3.6. The fixed symbol $B'$ (independent of $t$) is not justified here (Prop 4.4.2 gives some $B'$ birational to $B$ for each $t$); harmless, settled by Prop 4.5.2.",
  passes={"restate": "For t outside a countable subset of U, Y_t carries a Lagrangian fibration p_t:Y_t→B' with X_t⇢Y_t commuting with fibrations.",
          "attack": "Projective t: NS(X_t)⊄η^⊥, Prop 4.4.2 does not apply — excluded by 'very general'.",
          "proof_steps": "Thm 3.0.7 ⇒ NS⊂η^⊥ very generally: GAP (citation loose; direct period argument works); X_t⇢Y_t bimeromorphic: OK (Lemma 4.3.6); apply Prop 4.4.2: OK.",
          "hypothesis_ledger": "Prop 4.4.2 hypotheses (HK, Lagrangian fibration, NS⊂η^⊥) available for very general t∈U.",
          "cross_statement": "Lemma 4.3.6 / Prop 4.0.1 write '0 ∈ U' while concluding X_0 is hyperkähler — likely OCR loss of an overline (0 ∈ closure of U); outside this batch, flag to orchestrator."}))
reviews.append(R(claim_id="C51", confidence=0.65, prover_hint="prove",
  prover_note="informal: around each very general t, local Torelli identifies Y with the ST family of Y_t; take V = union of these neighbourhoods.",
  evidence="The proof proves less than stated: its last sentence is 'the restriction of Y→𝔻 to V is a Shafarevich–Tate family in a neighborhood of a very general point of V', and openness of $V$ (defined as all $t\\in U$ with $Y_t$ fibred over $B'$) is asserted, not shown at non-very-general points. Fillable: for very general $t$, Y agrees with the ST family of $Y_t$ on a disc $W_t$; for $t'\\in W_t$ the ST family of $Y_{t'}$ is the translate of that of $Y_t$, so Y is locally ST at every point of $W_t$; $V=\\bigcup_t W_t\\cap U$ is open dense (very general points are dense). Local Torelli applies since both families pass through the same marked point with the same period image (needs $\\eta_{Y_t}\\propto\\eta$, which follows from the bimeromorphism commuting with fibrations and Pic(B) of rank one). GAP, not a defect.",
  passes={"restate": "∃ V⊂U open dense such that Y|_V is (locally) the ST family of its fibres.",
          "attack": "Disconnected V; non-Hausdorff marked moduli — local Torelli still gives local agreement.",
          "proof_steps": "very general t fibred: OK (C50); period images coincide: GAP (η-matching); local Torelli ⇒ coincide near t: OK; 'V open and dense': GAP (only neighbourhoods of very general points shown).",
          "hypothesis_ledger": "Uses C50 and Thm 4.3.4(2).",
          "cross_statement": "Step 4 / C53 needs Y_t≅Y'_t on all of V, which requires agreement on each component of V — see C53."}))
reviews.append(R(claim_id="C52", confidence=0.65, prover_hint="prove",
  prover_note="informal: pick projective t in each component of V (dense), η-preserving birational map ⇒ fibrations correspond ⇒ B≅B' (Mat14); base constant along ST family.",
  evidence="The proof treats one $t\\in V$ with $NS(X_t)\\not\\subset\\eta^\\perp$ and concludes 'for all $t\\in V$'. This needs (i) such $t$ in each connected component of $V$ (true: projective twists, e.g. torsion points of Ш, are dense — Cor 2.2.8) and (ii) that the base $B'$ is constant along the ST family on each component (true: ST deformations keep the base). Neither is said. For the chosen $t$: $X_t$ projective by Thm 3.0.7(3)⇒(2); $Y_t$ Kähler and bimeromorphic to a projective manifold, hence Moishezon, hence projective; the bimeromorphism comes from Lemma 4.3.6; it preserves $\\eta$ since the period lines $\\{\\sigma+t\\eta\\}$ coincide; an $\\eta$-preserving birational map of projective HK manifolds identifies the section rings of $\\eta$, so the fibrations correspond and [Mat14, Cor 2] applies. GAPs fillable.",
  passes={"restate": "For all t∈V, base B' of p_t is isomorphic to B.",
          "attack": "A component of V with no projective point — impossible since projective t are dense.",
          "proof_steps": "choose t with NS⊄η^⊥: GAP (existence in each part of V); X_t, Y_t projective: OK; birational: OK; preserves η ⇒ commutes: OK; Mat14 ⇒ B≅B': OK; extend to all t∈V: GAP.",
          "hypothesis_ledger": "Thm 3.0.7 needs projective base X and φ∈Ш' (ok after reduction as in proof of Cor 3.0.8).",
          "cross_statement": "Consistent with C50/C51."}))
reviews.append(R(claim_id="C53", confidence=0.55, prover_hint="unclear",
  prover_note="Not checkable from the manuscript: the three families are undefined (OCR truncation) and the final step is deferred word-for-word to [Per17, Lemma 2.6].",
  evidence="The definitions of the three families are missing ('Consider the following three families …:' followed by nothing). The conclusion (Γ contains a component of the graph of a bimeromorphism) is deferred to [Per17, Lemma 2.6] / [Huy99, Thm 4.3]. Checkable parts: (a) [Bou01] (positive square + positive on all rational curves ⇒ ±Kähler) applied correctly; (b) Lemma 4.4.1 needs NS(Y'_t)⊂η^⊥ — true for very general t by the period argument; (c) openness of Kählerness gives V' dense open: OK. GAP: the proof uses isomorphisms $f_t:Y'_t\\to Y_t$ for every $t\\in V$; Prop 4.5.1 only gives that Y is locally ST, so $Y_t\\cong Y'_t$ is established on the component of V containing τ (the agreement set is open and closed there by translating ST families), but V need not be connected and $t_m\\to0$ must be taken in that component. The volume display has a pullback-direction error, reported on C54. Minor inconsistency: α_t is said to be positive on fibres of $p_t : Y'_t \\to B'$ while Step 4 defines Y' as the ST family of a fibration over B.",
  passes={"restate": "Y_0 and Y'_0 (Y' = ST family of p_τ: Y_τ→B) are bimeromorphic.",
          "attack": "Non-separated points in marked moduli are bimeromorphic (Huybrechts) — conclusion is the expected one.",
          "proof_steps": "β_t family: OK; α_t family: OK; ±Kähler via Bou01: OK; V' dense open: OK; isomorphisms f_t on V: GAP; volume bound: wrong as written but harmless (C54); Bishop limit: OK; graph component: deferred.",
          "hypothesis_ledger": "Needs Y_t Kähler ∀t (Lemma 4.3.6), C51, C54.",
          "cross_statement": "Families undefined; see C54 for the f_m^* direction."}))
q54 = "\\mathrm{vol}(\\Gamma_m) = \\int_{Y_m} (\\beta_m + f_m^* \\alpha_m)^{2n}"
assert q54 in paper, "quote C54"
reviews.append(R(claim_id="C54", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
  category="Algebraic manipulation",
  defect_location="proof of Lemma 4.6.1, the two volume displays (l. 545-553)",
  exact_quote=q54,
  evidence="$f_m: Y'_m\\to Y_m$ and $\\alpha_m$ lives on $Y'_m$, so $f_m^*\\alpha_m$ is a form on $Y'_m$, not on $Y_m$; the integrand $\\beta_m+f_m^*\\alpha_m$ over $Y_m$ is ill-typed. Parametrising $\\Gamma_m$ by $y\\mapsto(f_m^{-1}y,y)$ gives $\\mathrm{vol}(\\Gamma_m)=\\frac1{(2n)!}\\int_{Y_m}(\\beta_m+(f_m^{-1})^*\\alpha_m)^{2n}$ (or $\\int_{Y'_m}(\\alpha_m+f_m^*\\beta_m)^{2n}$). The paper's own convention $f_t^*=(g'_t)^{-1}\\circ g_t: H^2(Y_t)\\to H^2(Y'_t)$ confirms the mismatch, and the limit display repeats it: $(g'_0)^{-1}\\circ g_0([\\alpha_0])$ applies $g_0$ (defined on $H^2(Y_0)$) to $[\\alpha_0]\\in H^2(Y'_0)$; the correct class is $g_0^{-1}\\circ g'_0([\\alpha_0])$. Toy linear check (checks/C54_graph_volume_direction.py, $A$ with det 6): true density $\\beta+(f^{-1})^*\\alpha$ = `a/6 + b`; transport by $f$ = `6*a + b`; `equal? False`. The conclusion (volumes converge, hence bounded) survives with the corrected class; the $1/(2n)!$ normalisation is irrelevant for boundedness.",
  checks=["checks/C54_graph_volume_direction.py"],
  passes={"restate": "vol(Γ_m) is a cohomological integral of classes converging to a finite limit, so bounded.",
          "attack": "Direction of transport of α_m — toy computation shows f vs f^{-1} give different values.",
          "proof_steps": "volume formula: WRONG as written (pullback direction); cohomological: OK after fix; limit with (g'_0)^{-1}∘g_0: WRONG direction (should be g_0^{-1}∘g'_0); boundedness: OK.",
          "hypothesis_ledger": "Uses f_t^*=(g'_t)^{-1}∘g_t (l. 539-541) and continuity of α_t, β_t.",
          "cross_statement": "Inconsistent with the paper's own convention f_t^*: H^2(Y_t)→H^2(Y'_t)."},
  alternate_readings=["If f_m^* is read loosely as 'transport α_m to Y_m' (i.e. (f_m^{-1})^*) the first display is correct, but the limit formula would then need g_0^{-1}∘g'_0. Under the literal reading both are ill-typed. Boundedness survives either way."],
  prover_hint="prove", prover_note="With (f_m^{-1})^* in place of f_m^*, vol(Γ_m) = (1/(2n)!)∫(β_m+(f_m^{-1})^*α_m)^{2n} → finite limit; boundedness holds."))
reviews.append(R(claim_id="C55", confidence=0.78, prover_hint="prove",
  prover_note="informal: Γ Lagrangian for P_X^*(σ_X+tπ^*α)−P_Y^*(σ_Y+tp^*α) ∀t; linear fact (C56) ⇒ Γ_reg complex in X_t×Y_t; Reiffen ⇒ complex subvariety; projections give f_t.",
  evidence="Checked: $f^*\\sigma_Y=\\sigma_X$ (a normalisation; rescaling σ_Y only reparametrises $t$) and $p\\circ f=\\pi$ make $\\Gamma$ isotropic for the complex form (8) for every $t$ on the open set where $f$ is an isomorphism, hence on $\\Gamma_{reg}$ by continuity; $\\dim_{\\mathbb R}\\Gamma=4n$ is half of $\\dim_{\\mathbb R}(X\\times Y)$, so Lagrangian. The linear fact (C56) makes $T\\Gamma_{reg}$ $(I_t,J_t)$-invariant, so $\\Gamma_{reg}$ is a complex submanifold; [Rei70] upgrades this to a complex subvariety (GAP: depends on the exact statement of Reiffen's theorem, not checkable here). Projections of $\\Gamma_t$ are the same set maps as for $\\Gamma$, degree one, holomorphic in the new structures, so $f_t$ is bimeromorphic and commutes with $\\pi$, $p$ (holomorphic on $X_t$, $Y_t$ by Def 2.2.3).",
  passes={"restate": "f:X⇢Y bimeromorphic with p∘f=π ⇒ ∀t, ∃ f_t: X_t⇢Y_t bimeromorphic commuting with fibrations.",
          "attack": "Normalisation of σ_Y: Y_t depends on σ; with f^*σ_Y=σ_X imposed, fine.",
          "proof_steps": "Γ Lagrangian for σ form: OK; π^*α terms cancel: OK; Lagrangian for (8): OK; (8) holomorphic symplectic on X_t×Y_t: OK; linear fact: OK (C56); smooth points complex: OK; Rei70: GAP (citation); f_t bimeromorphism: OK.",
          "hypothesis_ledger": "Kähler α on B used only as a closed (1,1)-form (Def 2.2.3); same base B for X and Y used in the cancellation.",
          "cross_statement": "Consistent with Remark 4.7.2 and Cor 4.7.3."}))
reviews.append(R(claim_id="C56", confidence=0.92, prover_hint="prove",
  prover_note="L+iL is ω-isotropic (ω(x,iy)=iω(x,y)=0); complex isotropic ⇒ dim_C ≤ m ⇒ dim_R(L+iL) ≤ 2m = dim_R L ⇒ L = L+iL.",
  evidence="Proof: for $x,y\\in L$, $\\omega(x,iy)=i\\omega(x,y)=0$, so $L+iL$ is a complex $\\omega$-isotropic subspace, hence $\\dim_{\\mathbb C}(L+iL)\\le m$ where $\\dim_{\\mathbb C}V=2m$; so $\\dim_{\\mathbb R}(L+iL)\\le 2m=\\dim_{\\mathbb R}L$ and $L=L+iL$ is complex. Numerical check (checks/C56_lagrangian_complex.py): maximal real isotropic subspaces have real dims 2,4,6,8 for n=1..4 and all are $i$-invariant. Alternate reading (Lagrangian for $\\mathrm{Re}\\,\\omega$ only) is false: n=1, $L=\\mathrm{span}_{\\mathbb R}(e_1,ie_2)$ has $\\omega(e_1,ie_2)=i$, real part 0, but $ie_1\\notin L$ — excluded because the proof of 4.7.1 shows the complex form (8) vanishes on Γ.",
  checks=["checks/C56_lagrangian_complex.py"],
  passes={"restate": "V complex, ω nondegenerate ℂ-bilinear alternating, L real subspace with ω|_{L×L}=0 and dim_R L = dim_C V ⇒ iL = L.",
          "attack": "n=1..4 random maximal isotropic: all complex. Re-ω reading fails but is not the paper's reading.",
          "proof_steps": "no proof given ('immediate'); short proof above: OK.",
          "hypothesis_ledger": "Needs isotropy for the complex-valued form and the half-dimension condition.",
          "cross_statement": "Used in C55 exactly in the complex-valued sense."},
  alternate_readings=["Lagrangian w.r.t. the complex form ω (Re and Im vanish): true.",
                      "Lagrangian w.r.t. Re ω only: false (counterexample above); not the intended reading."]))
for r in reviews:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper
out = os.path.join(AUD, 'audit', 'adversary_B07.json')
json.dump({"reviews": reviews}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("wrote", out, len(reviews))
