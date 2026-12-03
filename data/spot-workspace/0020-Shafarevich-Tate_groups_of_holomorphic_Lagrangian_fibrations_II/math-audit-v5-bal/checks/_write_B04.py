import json, os
AUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf-8').read()


def R(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None,
                category=None, defect_location=None, exact_quote=None, evidence="",
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
                passes={}, alternate_readings=[], prover_hint="prove", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    return base


rev = []
rev.append(R(
    claim_id="C25", confidence=0.93, checks=["checks/C25_torsion.py"],
    evidence=("For $\\Lambda=p(H^2(X,\\mathbb Z))\\subset H^{0,2}(X)\\cong\\mathbb C$: $x+\\Lambda$ is torsion iff "
              "$nx\\in\\Lambda$ for some $n\\ge1$ iff $x\\in\\mathbb Q\\Lambda$, and $\\mathbb Q\\Lambda=p(H^2(X,\\mathbb Q))$ "
              "since $p$ is $\\mathbb Q$-linear and $H^2(\\mathbb Q)=H^2(\\mathbb Z)\\otimes\\mathbb Q$. Script: "
              "`Q-span elements are torsion: True`. Density step: $p|_{H^2(\\mathbb R)}$ is $\\mathbb R$-surjective onto "
              "$H^{0,2}$ (images of Re sigma, Im sigma span it); continuous image of a dense set is dense. Transfer to "
              "$\\Sha^0$ via isogeny (equal $\\mathbb Q\\Lambda$ gives equal torsion subset) and the finite quotient is fine."),
    passes={"restate": "Tors(C/Λ) = QΛ/Λ with Λ = p(H^2(Z)).",
            "attack": "Λ of any rank, including non-discrete Λ; the identity is purely group-theoretic.",
            "proof_steps": "torsion description OK; surjectivity of real projection OK; density OK",
            "hypothesis_ledger": "needs only p Q-linear",
            "cross_statement": "consistent with Def 2.2.6 (isogeny via QΛ)"},
    prover_hint="prove",
    prover_note="Pure group theory: x+Λ torsion iff exists n>=1 with n•x ∈ Λ iff x ∈ Q-span(Λ)."))

rev.append(R(
    claim_id="C26", confidence=0.8,
    evidence=("$H^1(\\pi_*T_{X/B})\\cong H^1(\\Omega_B^{[1]})$ by Thm 2.1.11; $\\Omega_B^{[1]}\\cong R^1\\pi_*\\mathcal O_X$ by "
              "Cor 2.1.14; $H^1(R^1\\pi_*\\mathcal O_X)\\cong H^{0,2}(X)$ comes from Leray degeneration (Thm 2.1.16 Step 1 / "
              "[AR21, Prop 4.7] quoted in Thm 2.2.7), not from 2.1.11/2.1.14 as the sentence says (citation imprecision "
              "only). One-dimensionality from Thm 2.1.16 and $h^{0,2}=1$. '$H^{1,1}(R^1\\pi_*\\mathcal O_X)$' is a typo for "
              "$H^1$. The normalisation $[\\alpha]\\mapsto\\bar\\sigma\\mapsto 1$ is possible: $\\bar\\sigma\\ne0$ in $H^{0,2}$ and "
              "nonzero vectors of 1-dimensional spaces can be matched by rescaling."),
    passes={"restate": "Four 1-dim C-spaces are isomorphic; a normalisation is chosen.",
            "attack": "singular B handled by reflexive differentials; no degenerate case",
            "proof_steps": "iso1 OK (2.1.11); iso2 OK (2.1.14); iso3 OK via Leray (cited elsewhere); dim OK (2.1.16)",
            "hypothesis_ledger": "X irreducible hyperkähler needed for 2.1.14/2.1.16 (section context)",
            "cross_statement": "agrees with 2.2.1 and Thm 2.2.7"},
    prover_hint="unclear",
    prover_note="Informal only; chain 2.1.11 + 2.1.14 + Leray degeneration + 2.1.16."))

rev.append(R(
    claim_id="C27", confidence=0.6,
    evidence=("The proof is by reference: [AR21, Thm 3.9] under extra assumptions (smooth B, no multiple fibres in "
              "codim 1), with the claim that they are unused once $\\Omega^1_B$ is replaced by $\\Omega_B^{[1]}$ and "
              "$H^1(\\Omega^{[1]}_B)\\cong H^1(\\pi_*T_{X/B})\\cong\\mathbb C$ (Thms 2.1.11, 2.1.16). The inputs the paper "
              "re-proves (2.1.11 without the extra hypotheses; 2.1.16 for the dimension) are available. AR21's proof cannot "
              "be audited from the manuscript; no internal inconsistency found (Ш⁰ = image of $H^1(\\pi_*T)$, map (4), and "
              "the family over $\\mathbb A^1$ are consistent)."),
    passes={"restate": "For all t ∈ H^1(π_*T) ≅ C, X_t ≅ X^{φ_t} over B.",
            "attack": "t = 0 gives X; consistent",
            "proof_steps": "reduction to AR21: GAP (external)",
            "hypothesis_ledger": "'hyperkähler' needed for 2.1.16",
            "cross_statement": "consistent with 2.2.2 and the 2.2.9 normalisation"},
    prover_hint="unclear",
    prover_note="Citation claim; rests on AR21 Thm 3.9's proof not using smoothness of B."))

rev.append(R(
    claim_id="C28", confidence=0.85,
    evidence=("(4) together with $H^2(\\pi_*T_{X/B})\\cong H^2(\\Omega_B^{[1]})=0$ (Thms 2.1.11, 2.1.16) gives "
              "$\\Sha/\\Sha^0\\cong H^2(B,\\Gamma)$ exactly (Ш⁰ = image = kernel). Tensoring with $\\mathbb Q$ (flat, a filtered "
              "colimit) commutes with sheaf cohomology on compact $B$, so $H^2(\\Gamma)\\otimes\\mathbb Q\\cong "
              "H^2(\\Gamma_{\\mathbb Q})$, and $\\Gamma_{\\mathbb Q}\\cong R^1\\pi_*\\mathbb Q$ [AR21]. Consistent with the "
              "introduction's formula."),
    passes={"restate": "(Ш/Ш⁰)⊗Q ≅ H²(Γ_Q) ≅ H²(R¹π_*Q).",
            "attack": "needs right exactness of (4); holds",
            "proof_steps": "right exactness OK; ⊗Q commutation OK (standard, unstated); Γ_Q ≅ R¹π_*Q cited",
            "hypothesis_ledger": "Aut⁰ abelian (implicit) for the long exact sequence",
            "cross_statement": "agrees with the introduction and Thm C"},
    prover_hint="unclear",
    prover_note="Informal: long exact sequence plus flatness of Q."))

q = "Let π: X → B be a Lagrangian fibration on a holomorphic symplectic manifold, and φ ∈ III a torsion element."
assert q in paper
rev.append(R(
    claim_id="C29", outcome="MISSING_HYPOTHESIS", error_detected=True, confidence=0.7, severity="minor",
    category="Missing hypothesis",
    defect_location="Theorem 3.0.1 statement (l. 317) vs proof of 3.0.6, Step 1 (l. 357) and Step 2 (l. 372)",
    exact_quote=q,
    missing_hypothesis=("B is the base of a Lagrangian fibration on an irreducible hyperkähler manifold (e.g. X is a "
                        "Shafarevich–Tate twist of a hyperkähler manifold), so that Theorem 2.1.16, Corollary 2.1.14 / "
                        "Remark 2.1.15 and [SY22] apply"),
    stated_elsewhere=("Not stated for Theorem 3.0.1. Every use (Thm 3.0.7, with X projective hyperkähler and X^φ its "
                      "twist) satisfies it."),
    evidence=("The statement assumes only that X is (irreducible) holomorphic symplectic, i.e. not necessarily Kähler "
              "(Def 1.1.1). The proof uses the following. (i) l. 372: 'By Theorem 2.1.16, the cohomology groups "
              "$H^2(B,\\mathcal O_B)$ and $H^3(B,\\mathcal O_B)$ vanish'. Thm 2.1.16 is proved only for the base of a "
              "Lagrangian fibration on an irreducible **hyperkähler** manifold: its proof needs Cor 2.1.14, whose proof uses "
              "[Huy99] and Thm 2.1.13 for projective deformations, plus Kollár's decomposition. (ii) $H^3(B,\\mathbb Q)=0$ "
              "via [SY22], also a hyperkähler result. (iii) $h^0(\\mathcal O_{\\pi^{-1}(b)})=1$ for $b\\in B^{reg}$, 'see "
              "2.1.12', which is Remark 2.1.15 and is derived from Cor 2.1.14 (hyperkähler). (iv) Smooth fibres are abelian "
              "varieties, deduced in 2.1.5 from Thm 2.1.6 (hyperkähler). So the theorem as stated is not proved for a "
              "general holomorphic symplectic X. The weak hypothesis is deliberate: Thm 3.0.7 applies 3.0.1 to "
              "$X^{\\varphi}$ and $X^{\\varphi-\\psi}$, which are not yet known to be Kähler. In those applications B and the "
              "fibres are those of a projective hyperkähler X, so every input holds and the repair is local: add the "
              "hypothesis above.\n\nOther gaps (not findings): (a) Only a map is constructed. Bijectivity follows by "
              "applying the construction to $X^\\varphi$ and $-\\varphi$. Well-definedness is routine: independence of "
              "$s,s',f_{ij},\\mu_{ij}$; Pic⁰(X)=0 since $H^1(X)=0$; the ambiguity is a pullback from B, which is a rational "
              "multiple of η since rk Pic(B)=1. (b) Step 1, 'some multiple ... is actually the pullback of a line bundle on "
              "$U_{ij}$', extends a line bundle from $U_{ij}^{reg}$ across codim ≥ 2. This needs (Q-)factoriality of B, or "
              "a further multiple. The same issue sits in Lemma 3.0.5 Step 1 ('We can extend K′ to a line bundle K on S'), "
              "which is not in this batch."),
    passes={"restate": ("X irreducible holomorphic symplectic, φ torsion ⇒ a natural iso NS_Q(X)/η → NS_Q(X^φ)/η "
                        "preserving fibre-trivial and relatively ample classes."),
            "attack": "non-Kähler X: the inputs 2.1.14/2.1.16 are unavailable",
            "proof_steps": ("Step 1: Lemma 3.0.2/3.0.4 uses OK; Lemma 3.0.5 over B^reg OK (flatness by miracle flatness, "
                            "implicit); extension over Sing B GAP (factoriality). Step 2: λ cocycle OK; H^2(O_B^×) ≅ H^3(Z) "
                            "uses 2.1.16, whose hypothesis is not supplied for a general X; torsion OK; gluing OK; map "
                            "definition OK; bijectivity GAP (fillable). Step 3: OK (typo X for X^φ)."),
            "hypothesis_ledger": "torsion of φ used (Lemma 3.0.2); 'holomorphic symplectic' is insufficient for 2.1.16/2.1.14/SY22",
            "cross_statement": "Thm 2.1.16's hypothesis 'irreducible hyperkähler' is not supplied; the applications in 3.0.7 are fine"},
    alternate_readings=["If 'holomorphic symplectic manifold' is read as 'Shafarevich–Tate twist of an irreducible "
                        "hyperkähler manifold' (the only use case), the proof is complete up to routine gaps."],
    prover_hint="unclear",
    prover_note="Not formalisable; true under the added hypothesis that B is the base of a hyperkähler Lagrangian fibration."))

rev.append(R(
    claim_id="C30", confidence=0.88, checks=["checks/C30_cocycle.py"],
    evidence=("Additive cocycle $\\varphi_{ik}=\\varphi_{ij}+\\varphi_{jk}$; $r\\varphi_{ij}=\\beta_j-\\beta_i$; $\\gamma_i$ "
              "with $r\\gamma_i=\\beta_i$; $\\varphi'_{ij}=\\varphi_{ij}+\\gamma_i-\\gamma_j$ gives "
              "$r\\varphi'_{ij}=\\beta_j-\\beta_i+\\beta_i-\\beta_j=0$. $\\varphi'$ is a cocycle and differs from $\\varphi$ by a "
              "coboundary in the same sign convention. Script on random instances in $\\mathbb Q^2$: `violations: 0`. "
              "Gap (fillable): writing $\\beta_i=\\exp(v_i)$ with $v_i$ defined on all of $U_i$ needs $H^1(U_i,\\Gamma)=0$, "
              "since Def 1.1.4 only gives exp locally. This holds for small conic neighbourhoods or after refining, because "
              "Γ is constructible. 'rφ trivial in Ш' may need a refinement of the cover, which is harmless. "
              "$\\exp(v/r)^r=\\exp(v)$ holds since the vertical fields commute; Aut⁰ is abelian (implicit)."),
    passes={"restate": "An r-torsion class has a representing cocycle with rφ_ij = 0.",
            "attack": "r = 1 trivial; signs checked",
            "proof_steps": "coboundary OK; divisibility GAP (exp global on U_i); correction OK",
            "hypothesis_ledger": "r-torsion used",
            "cross_statement": "used in 3.0.6 Step 1"},
    prover_hint="prove",
    prover_note="In an abelian group with r-divisible β_i: φ'_ij = φ_ij + γ_i − γ_j, r•φ' = 0 by abel / linear_combination."))

rev.append(R(
    claim_id="C31", confidence=0.95,
    evidence=("$\\varphi_L(x)=x^*L\\otimes L^{-1}$ with $\\varphi_L(0)=\\mathcal O$ is a morphism to $A^\\vee$ (theorem of the "
              "square) and a homomorphism by rigidity [Mum, §4 Cor 1]. Then $\\varphi_L(t)^{\\otimes r}=\\varphi_L(rt)="
              "\\mathcal O_A$ and $(t^*L\\otimes L^{-1})^r=t^*L^r\\otimes L^{-r}$. Correct and standard."),
    passes={"restate": "rt = 0 ⇒ t^*L^r ≅ L^r.",
            "attack": "L ample or of degree 0, r = 1: fine",
            "proof_steps": "all OK",
            "hypothesis_ledger": "A an abelian variety, used for rigidity",
            "cross_statement": "applied fibrewise in 3.0.6 to smooth fibres (abelian varieties)"},
    prover_hint="unclear",
    prover_note="Not in Mathlib; the group-theoretic core is C32."))

rev.append(R(
    claim_id="C32", confidence=0.97, checks=["checks/C32_torsion_hom.py"],
    evidence=("$r\\varphi(t)=\\varphi(rt)=\\varphi(0)=0$. Exhaustive check of homomorphisms $\\mathbb Z/m\\to\\mathbb Z/n$, "
              "$m,n\\le 12$: `cases 7512 violations 0`. In multiplicative notation "
              "$(\\varphi_L(t))^r=t^*L^r\\otimes L^{-r}$ is OK."),
    passes={"restate": "A group homomorphism maps r-torsion to r-torsion.",
            "attack": "trivial",
            "proof_steps": "OK",
            "hypothesis_ledger": "homomorphism",
            "cross_statement": "OK"},
    prover_hint="prove",
    prover_note="map_nsmul: r • f t = f (r • t) = f 0 = 0."))

out = os.path.join(AUD, 'audit', 'adversary_B04.json')
json.dump({"reviews": rev}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("wrote", out, len(rev))
