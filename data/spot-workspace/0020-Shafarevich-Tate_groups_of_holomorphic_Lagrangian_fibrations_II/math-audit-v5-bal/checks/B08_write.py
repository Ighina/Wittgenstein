import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper = open(r'../paper.md', encoding='utf8').read()


def R(cid, outcome, err, conf, sev, cat, loc, quote, ev, passes, hint, note, mh=None, se=None,
      cx=None, checks=None, alt=None, new=None):
    if quote is not None:
        assert quote in paper, (cid, quote)
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev,
                category=cat, defect_location=loc, exact_quote=quote, evidence=ev,
                missing_hypothesis=mh, stated_elsewhere=se, counterexample=cx, checks=checks or [],
                passes=passes, alternate_readings=alt or [], prover_hint=hint, prover_note=note,
                new_claim_suggested=new)


SIGN_CX = (
    "Take $X$ a K3 surface with $NS(X)=0$ (very general, non-projective). It is compact holomorphic "
    "symplectic, Kähler hence Fujiki class C, and trivially a limit of hyperkähler manifolds (constant "
    "family). It contains no curves, so every condition quantified over curves / $NE(X)\\setminus 0$ / "
    "$NS(X)\\setminus 0$ is vacuous. Let $\\omega$ be a Kähler class and $\\beta=-\\omega\\in H^{1,1}(X)$: "
    "$q(\\beta)=q(\\omega)>0$, so $\\beta$ satisfies all hypotheses, but $\\beta$ is not Kähler "
    "($\\int\\beta\\wedge\\omega<0$; $\\beta$ lies in the component $-\\mathcal C_X$ of the positive cone). "
    "The positive cone $\\{q>0\\}\\subset H^{1,1}_\\mathbb R$ has two components (signature "
    "$(1,h^{1,1}-1)$) and $q$ is even in $\\beta$, so no hypothesis distinguishes $\\beta$ from $-\\beta$ "
    "when $X$ has no curves. The paper itself acknowledges this in the proof of Lemma 4.6.1: 'By [Bou01], "
    "$[\\alpha_t]$ or $-[\\alpha_t]$ is a Kähler class. Up to changing the sign...'. Boucksom's criterion "
    "characterises the Kähler cone as classes in the distinguished component $\\mathcal C_X$ (containing a "
    "Kähler class) positive on rational curves. Script checks/C62_qexpansion.py prints "
    "`q(x)= 3.81 q(-x)= 3.81` (evenness of q).")

rev = []
rev.append(R(
    "C57", "NO_DEFECT_FOUND", False, 0.7, None, None, None, None,
    "Proof chain: (i) for $t\\in V$, $Y'_t\\cong Y_t$ (Prop 4.5.1) admits a Lagrangian fibration over $B$ "
    "(Prop 4.5.2) bimeromorphic to $\\pi_t$ and commuting with fibrations (Cor 4.4.3, very general $t$); "
    "(ii) Prop 4.7.1 transports the bimeromorphism along the degenerate twistor line to "
    "$X_0\\dashrightarrow Y'_0$; (iii) Lemma 4.6.1 gives $Y'_0\\sim Y_0$, hyperkähler by Lemma 4.3.6. "
    "Gaps (fillable): Prop 4.7.1 needs $f^*\\sigma_Y=\\sigma_X$ and the same Kähler form $\\alpha$ on $B$ "
    "pulled back on both sides, and the parameters of the two ST families must match; this follows since "
    "the period images of $\\mathcal X,\\mathcal Y,\\mathcal Y'$ coincide (l. 538) and $f$ commutes with "
    "fibrations, but is not spelled out. Cor 4.4.3 gives the bimeromorphism only for very general "
    "$t\\in U$; one such $t$ lies in the open dense $V$. No concrete failure.",
    {"restate": "For the ST family X->D of Prop 4.0.1 (Kähler locus U accumulating at 0), X_0 is "
                "bimeromorphic to a hyperkähler manifold, hence Fujiki C.",
     "attack": "Literal '0∈U' makes X_0 Kähler already (claim trivial); intended reading 0 in the closure "
               "of U. No degenerate counterexample.",
     "proof_steps": "B≅B' OK (4.5.2); bimeromorphism commuting with fibrations OK (4.4.3); application of "
                    "Prop 4.7.1 GAP (matching α, σ normalisation, parameter); Lemma 4.6.1 OK as cited; "
                    "Fujiki C from bimeromorphic to HK OK.",
     "hypothesis_ledger": "U nonempty and accumulating at 0 used via Lemma 4.3.6 and 4.6.1.",
     "cross_statement": "Consistent with the Step 5 outline (l. 432)."},
    "unclear", "Not formalisable; informal chain Cor 4.4.3 + Prop 4.5.2 + Prop 4.7.1 + Lemma 4.6.1.",
    alt=["'0 ∈ U' literal (trivial) vs '0 ∈ closure(U)' (intended); claim survives under both."]))

rev.append(R(
    "C58", "COUNTEREXAMPLE", True, 0.7, "minor", "Counterexample",
    "Theorem 4.8.1 statement, conclusion (l. 585)",
    "Then X is hyperkähler and β is a Kähler class on X⁴.",
    SIGN_CX + " Caveat: the conclusion carries a footnote marker '⁴' whose text is not in the manuscript "
    "file; it may restrict $\\beta$ to the positive-cone component or say 'β or −β', in which case the "
    "citation is fine. As quoted, the theorem is false.",
    {"restate": "X compact hol. symplectic, Fujiki C, limit of HK; β∈H^{1,1} with q(β)>0, β·C>0 on "
                "rational curves, q(β,ξ)≠0 for ξ∈NS\\0 ⇒ X HK and β Kähler.",
     "attack": "Sign symmetry β↦−β: all three hypotheses survive when X has no rational curves and NS=0; "
               "the conclusion cannot hold for both.",
     "proof_steps": "cited, no proof",
     "hypothesis_ledger": "Missing: β in the component of the positive cone containing Kähler classes "
                          "(or conclusion 'β or −β').",
     "cross_statement": "Lemma 4.6.1 (l. 546) uses Bou01 with the sign ambiguity, consistent with the "
                        "counterexample."},
    "refute", "Witness: K3 with NS=0, β=−ω; or repair the conclusion to '±β Kähler'.",
    mh="β lies in the connected component of {q>0} containing Kähler classes, or weaken the conclusion "
       "to 'β or −β is Kähler'.",
    se="Not stated; the text of footnote 4 is missing from the file.",
    cx="X = K3 surface with NS(X)=0, β = −ω for ω Kähler.", checks=["checks/C62_qexpansion.py"]))

rev.append(R(
    "C59", "COUNTEREXAMPLE", True, 0.88, "minor", "Counterexample",
    "Corollary 4.8.2, conclusion (l. 594)",
    "Then X is hyperkähler, and β is a Kähler class on X.",
    SIGN_CX + " Hypothesis 2 ('β·c>0 for any c∈NE(X)') is vacuous for $c\\neq0$ (charitable reading "
    "excluding $c=0$; literally it would be unsatisfiable). So $\\beta=-\\omega$ satisfies the corollary's "
    "hypotheses and is not Kähler. Even with curves: a K3 with $NS=\\mathbb Z C$, $C^2=-2$ (only curve "
    "$C$), $\\beta=-s_C(\\omega)$ ($s_C$ the reflection in $C$) has $q(\\beta)>0$, "
    "$\\beta\\cdot C=\\omega\\cdot C>0$, $\\beta\\in-\\mathcal C_X$. The first conclusion (X hyperkähler) "
    "is unaffected and is the only part used downstream (Prop 4.8.3), hence minor.",
    {"restate": "X compact hol. symplectic, Fujiki C, limit of HK; β∈H^{1,1} with q(β)>0 and β·c>0 for all "
                "c∈NE(X)\\0 ⇒ X HK and β Kähler.",
     "attack": "β↦−β symmetry when NE(X) is small; verified counterexample K3 with NS=0.",
     "proof_steps": "β satisfies (1),(2) of Thm 4.8.1 OK; 𝔚 countable union of hyperplanes OK; "
                    "neighbourhood of β satisfying (1),(2) GAP (see C60); very general β'∉𝔚 OK; X HK by "
                    "Thm 4.8.1 OK; 'β Kähler iff (1),(2)' by Bou01 WRONG (needs β∈C_X).",
     "hypothesis_ledger": "Missing: β in the positive-cone component of the Kähler classes. Literal "
                          "c=0∈NE(X) makes (2) unsatisfiable; read as c≠0.",
     "cross_statement": "Contradicts the paper's own use of Bou01 in Lemma 4.6.1 ('[α_t] or −[α_t] is a "
                        "Kähler class')."},
    "refute", "Witness K3 with NS=0, β=−ω; true repair: X HK and ±β Kähler.",
    mh="β in the component of the positive cone containing a Kähler class.",
    se="No; the paper elsewhere (Lemma 4.6.1, l. 546) explicitly allows −[α_t].",
    cx="K3 surface, NS=0, β=−ω.", checks=["checks/C62_qexpansion.py"],
    alt=["c ranges over NE(X) including 0: hypothesis (2) never holds, claim vacuously true",
         "c over nonzero classes / curve classes: claim false (counterexample)"]))

rev.append(R(
    "C60", "PROOF_DEFECT", True, 0.85, "minor", "Misapplied result",
    "proof of Corollary 4.8.2, last sentence (l. 600)",
    "A class β ∈ H¹,¹(X) on a hyperkähler manifold X is Kähler if and only if it satisfies the two "
    "assumptions of the corollary [Bou01, Théorème 1.2]",
    "Boucksom's theorem: on an HK manifold, $\\beta\\in H^{1,1}_\\mathbb R$ is Kähler iff "
    "$\\beta\\in\\mathcal C_X$ (the component of $\\{q>0\\}$ containing Kähler classes) and "
    "$\\beta\\cdot C>0$ for all rational curves. 'q(β)>0' does not select the component; $-\\omega$ "
    "satisfies both assumptions on a K3 with $NS=0$ but is not Kähler. The paper's own Lemma 4.6.1 states "
    "the correct form ('$[\\alpha_t]$ or $-[\\alpha_t]$ is a Kähler class'). Separately, 'There is a "
    "neighborhood U of β ... such that every β′∈U satisfies the assumptions' is a GAP: "
    "$\\{\\beta:\\beta\\cdot c>0\\ \\forall c\\in NE(X)\\setminus0\\}$ is an intersection of infinitely many "
    "open half-spaces and need not be open when NE(X) is not closed or finitely generated; no concrete "
    "failure found (once X is HK, the relevant set inside $\\mathcal C_X$ is the open Kähler cone). The "
    "neighbourhood step only feeds 'X hyperkähler', which survives.",
    {"restate": "(a) there is an open neighbourhood of β in H^{1,1} whose elements satisfy q>0 and "
                "positivity on NE(X); (b) a very general β' avoids 𝔚; (c) Bou01: on HK X, β Kähler ⇔ "
                "(1),(2).",
     "attack": "(c) fails for β=−ω on K3 with NS=0; (a) openness of positivity on a possibly non-closed "
               "cone.",
     "proof_steps": "q>0 open OK; positivity on NE(X) open GAP; avoiding countably many hyperplanes OK; "
                    "Bou01 iff WRONG (sign/component).",
     "hypothesis_ledger": "Bou01 requires β in C_X; not provided.",
     "cross_statement": "Inconsistent with Lemma 4.6.1's use of Bou01."},
    "refute", "Bou01 iff as stated refuted by K3 with NS=0, β=−ω; neighbourhood part unclear.",
    cx="K3 with NS=0, β=−ω.", checks=["checks/C62_qexpansion.py"]))

rev.append(R(
    "C61", "NO_DEFECT_FOUND", False, 0.7, None, None, None, None,
    "Case NS(X)⊄η^⊥: Thm 3.0.7 applies to $X_0$ viewed as a Sha'-twist of a projective member of the "
    "family (exists by Huy99 as in Cor 2.1.14), giving X projective; OK modulo that remark. Case NS⊂η^⊥: "
    "Lemma 4.4.1 is stated for a hyperkähler X but applied to $X_0$, not yet known Kähler: GAP; its proof "
    "only needs a BBF form and BBF-duality of curve classes into NS, available since $X_0$ is bimeromorphic "
    "to an HK (Cor 4.7.3); fillable. 'NE(X/Y)' is a typo for NE(X/B). Construction of β (C62): "
    "$\\beta'\\cdot c=\\beta''\\cdot c>0$ since the (2,0)+(0,2) parts integrate to 0 on curves; "
    "$\\eta\\cdot c=0$ for fibre curves; $q(\\beta'+k\\eta)=q(\\beta')+2kq(\\beta',\\eta)>0$ for k≫0 "
    "because $q(\\beta',\\eta)=q(\\beta'',\\eta)>0$ ($\\eta\\in H^{1,1}(X)$ is orthogonal to "
    "$H^{2,0}\\oplus H^{0,2}$; $\\beta''$ Kähler on $X_t$, $\\eta$ nef isotropic nonzero). The conclusion "
    "uses only the HK part of Cor 4.8.2, unaffected by the sign defect in C59. Limit-of-HK hypothesis "
    "comes from U accumulating at 0.",
    {"restate": "ST family over 𝔻, X_t Kähler for t∈U, 0∈closure(U), X_0 Fujiki C ⇒ X_0 Kähler.",
     "attack": "Literal 0∈U trivialises; no counterexample.",
     "proof_steps": "projective case OK (GAP: which member Thm 3.0.7 is applied to); Lemma 4.4.1 on "
                    "non-Kähler X_0 GAP; NE(X/Y) typo; β'' positivity OK; Hodge projection OK; "
                    "q-expansion OK (q(η)=0); q(β',η)>0 unstated but true; apply Cor 4.8.2 OK.",
     "hypothesis_ledger": "Fujiki C used for Cor 4.8.2; U used for β'' and limit-of-HK.",
     "cross_statement": "Depends only on the HK part of Cor 4.8.2."},
    "unclear", "Not formalisable; route Cor 4.8.2 with β=β'+kη.", alt=["0∈U literal vs closure"]))

rev.append(R(
    "C62", "NO_DEFECT_FOUND", False, 0.85, None, None, None, None,
    "Expansion: $q(\\beta'+k\\eta)=q(\\beta')+2kq(\\beta',\\eta)+k^2q(\\eta)$ and $q(\\eta)=0$ for a "
    "pullback from the base of a Lagrangian fibration, so the displayed formula is correct. Positivity for "
    "large k requires $q(\\beta',\\eta)>0$ (script: with $q(\\beta',\\eta)\\le0$ it fails). Unstated but "
    "true: $\\eta$ is (1,1) on every $X_t$ since $q(\\sigma+t\\eta,\\eta)=0$, so "
    "$q(\\beta',\\eta)=q(\\beta'',\\eta)$, and $\\beta''$ Kähler on $X_t$ with $\\eta$ nonzero nef isotropic "
    "gives $q(\\beta'',\\eta)>0$ (random test in signature (1,19): 0 failures in $10^5$). Script output: "
    "`q(b'+k eta) = k**2*qe + 2*k*qbe + qb ; with q(eta)=0 -> 2*k*qbe + qb`, "
    "`random trials with q(x,y)<=0 (same component): 0`.",
    {"restate": "q symmetric bilinear, q(η)=0 ⇒ q(β'+kη)=q(β')+2kq(β',η); positive for k≫0 when "
                "q(β',η)>0.",
     "attack": "q(β',η)≤0 breaks it; shown not to occur here.",
     "proof_steps": "expansion OK; q(η)=0 OK (standard); q(β',η)>0 unstated, true.",
     "hypothesis_ledger": "Needs q(β',η)>0; follows from Kähler β'' and nef η.",
     "cross_statement": "OK"},
    "prove", "Bilinear expansion plus archimedean choice of k, with q(β',η)>0 as hypothesis.",
    checks=["checks/C62_qexpansion.py"]))

rev.append(R(
    "C63", "NO_DEFECT_FOUND", False, 0.7, None, None, None, None,
    "Hypothesis '0∈U' read literally says $X_0$ is already Kähler, so the claim is immediate; 'non-empty "
    "and 0∈U' is redundant, and the intended hypothesis is $0\\in\\overline U$ (the proof uses sequences "
    "$t_m\\to0$). Under the intended reading the proof assembles Lemma 4.3.6, Cor 4.4.3, Props 4.5.1-2, "
    "Lemma 4.6.1, Cor 4.7.3 and Prop 4.8.3. The final sentence cites 'a version of [Per17, Theorem 1.15] "
    "in Lemma 4.6.1', a mis-reference for Prop 4.8.3 / Cor 4.8.2 (cosmetic). Only the 'X hyperkähler' "
    "part of Cor 4.8.2 is used, so the sign defect in C59/C60 does not propagate.",
    {"restate": "X IHS with Lagrangian fibration; ST family over 𝔻; Kähler locus U nonempty, "
                "0∈closure(U) ⇒ X HK.",
     "attack": "Literal reading trivial; no counterexample.",
     "proof_steps": "six-step chain OK/GAP as in the components; reference typo.",
     "hypothesis_ledger": "U accumulating at 0 used in 4.3.6, 4.6.1, 4.8.3.",
     "cross_statement": "The sign issue of Cor 4.8.2 does not affect it."},
    "unclear", "Not formalisable.",
    alt=["0∈U (trivial, true)", "0∈closure(U) (intended; proof plausible)"]))

rev.append(R(
    "C64", "NO_DEFECT_FOUND", False, 0.7, None, None, None, None,
    "Reduction (l. 400): apply Prop 4.0.1 to $X^\\varphi$ with the disk in its ST family. Needs (a) Kähler "
    "twists accumulating at $X^\\varphi$: Cor 3.0.8 (open dense in Sha', and $\\varphi+\\Sha^0\\subset\\Sha'$); "
    "(b) $X^\\varphi$ irreducible holomorphic symplectic: Theorem B gives $H^0(\\Omega^2)=\\mathbb C\\sigma$; "
    "simple connectivity is not established in the cited lines (only $H^1(X^\\varphi,\\mathbb Q)=0$): GAP. "
    "Sha' definitions at l. 30 and l. 37 agree ($\\bar\\varphi=0$ in $\\Sha/\\Sha^0\\otimes\\mathbb Q$ iff "
    "$r\\varphi\\in\\Sha^0$).",
    {"restate": "π:X→B Lagrangian on IHK X, φ with rφ∈Sha^0 ⇒ X^φ Kähler.",
     "attack": "Torsion φ: projective by Thm 3.0.7, consistent. φ∈Sha^0 general: covered by Prop 4.0.1.",
     "proof_steps": "Cor 3.0.8 density OK; apply 4.0.1 OK; IHS of X^φ GAP.",
     "hypothesis_ledger": "r>0 places φ in a Sha^0-coset of a torsion class.",
     "cross_statement": "Sha' definitions consistent."},
    "unclear", "Not formalisable."))

json.dump({"reviews": rev}, open('audit/adversary_B08.json', 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)
print("ok", len(rev))
