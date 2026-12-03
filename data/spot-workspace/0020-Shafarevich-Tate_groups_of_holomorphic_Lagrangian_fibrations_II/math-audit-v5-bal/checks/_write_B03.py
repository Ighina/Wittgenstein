import json, os
AD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(AD, '..', 'paper.md'), encoding='utf-8').read()
Q23 = "The image of $T_{\\mathbb{Q}}(X)$ under the Hodge projection coincides with the image of $H^2(X, \\mathbb{Q})$."
Q20 = "Let π: X → B be a Lagrangian fibration on an irreducible hyperkähler manifold X. Then the group Ш⁰ is isogenous to"
for q in (Q23, Q20):
    assert q in paper, q
out_ce = ("Q-dim p(H^2(Q)) = 21; Q-dim p(T_Q)=p(W_Q) = 20; dim(NS+T) = 21 of 22 "
          "(checks/C23_degenerate_NS.py, K3 lattice U^3+E8(-1)^2, eta isotropic, NS_Q = Q eta)")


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
    claim_id="C17", confidence=0.75,
    evidence=("Step 1: by Cor 2.1.14 and the Kollár decomposition, $h^{0,k}(X)=\\sum_i h^{k-i}(R^i\\pi_*\\mathcal O_X)$; "
              "since $h^{0,k}$ is $1$ for even $k\\le 2n$ and $0$ otherwise, at most one term is nonzero per even $k$. "
              "Step 2: $\\bar\\sigma\\in F^1H^{0,2}\\setminus F^0$, and multiplicativity gives $\\bar\\sigma^i\\in F^i$; if $\\bar\\sigma^i\\in F^{i-1}$ "
              "then $\\bar\\sigma^n\\in F^{n-1}H^{0,2n}=0$ (since $H^{n+k}(B,\\cdot)=0$ for $k>0$), contradicting $\\bar\\sigma^n\\ne0$. "
              "So $H^i(R^i)\\ne0$ for $i\\le n$, which gives $H^j(\\Omega^{[i]}_B)=\\mathbb C$ iff $i=j\\le n$, as for $\\mathbb P^n$. "
              "GAP (fillable): [Kol86] is stated for projective morphisms while $X$ need not be projective. The Kähler version "
              "(Saito/Takegoshi) gives the same decomposition, or one can pass to a projective Shafarevich–Tate twist, since "
              "$R^i\\pi_*\\mathcal O$ and $h^{0,k}$ do not change."),
    passes=dict(restate="For all i,j: H^j(B,Omega_B^[i]) = C if i=j<=n, 0 otherwise.",
                attack="n=1 (elliptic K3 over P^1): H^0(O)=H^1(Omega^1)=C, others 0; consistent.",
                proof_steps="Cor2.1.14 OK; Kollar decomposition GAP (projective hyp, Kahler version exists); degeneration formula OK; parity OK; sigma in F^1 minus F^0 OK; multiplicativity OK; F^{n-1}H^{0,2n}=0 OK; contradiction OK.",
                hypothesis_ledger="irreducible HK used for h^{0,k} values and sigma^n != 0.",
                cross_statement="Uses Cor 2.1.14 (not necessarily projective) consistently."),
    prover_hint="prove", prover_note="Leray degeneration + multiplicativity of the Leray filtration on powers of sigma-bar; informal only."))
rev.append(R(
    claim_id="C18", confidence=0.85,
    evidence=("$H^2(\\pi_*T_{X/B})\\cong H^2(\\Omega_B^{[1]})$ by Thm 2.1.11, and Thm 2.1.16 with $(i,j)=(1,2)$ gives $0$. "
              "So $\\Sha\\to H^2(\\Gamma)\\to 0$ is exact. $H^1(\\Omega_B^{[1]})\\cong\\mathbb C$ by Thm 2.1.16 with $i=j=1\\le n$. "
              "The text writes $\\Omega^1_B$ for $\\Omega^{[1]}_B$ (notation only)."),
    passes=dict(restate="H^2(pi_*T)=0 hence Sha->H^2(Gamma) surjective; dim H^1(pi_*T)=1.",
                attack="n=1 trivially fine.", proof_steps="all OK",
                hypothesis_ledger="n>=1 implicit.", cross_statement="consistent with (6)."),
    prover_hint="prove", prover_note="Direct from Thm 2.1.11, Thm 2.1.16 and the long exact sequence."))
rev.append(R(
    claim_id="C19", confidence=0.6,
    evidence=("$\\Sha^0=H^1(\\pi_*T)/\\mathrm{im}\\,H^1(\\Gamma)$ is exactness of (4). $\\Gamma\\subset R^1\\pi_*\\mathbb Q$ via $f_\\omega$ and "
              "$\\Gamma\\otimes\\mathbb Q\\cong R^1\\pi_*\\mathbb Q$. $B$ is compact, so $H^1(B,\\Gamma)$ and $H^1(B,R^1\\pi_*\\mathbb Z)$ are finitely "
              "generated and $H^1(\\cdot)\\otimes\\mathbb Q=H^1(\\cdot\\otimes\\mathbb Q)$. The two images in $\\mathbb C$ therefore have the same "
              "$\\mathbb Q$-span and are commensurable, which gives an isogeny (Def 2.2.6). The literal wording 'a quotient of (5) by a "
              "finite subgroup' needs one image to contain the other, and the text does not prove that. The imprecision is harmless: "
              "Thm 2.2.7 uses only the isogeny."),
    passes=dict(restate="Sha^0 = H^1(pi_*T)/im H^1(Gamma), isogenous to (5).",
                attack="Gamma and R^1Z are only commensurable.",
                proof_steps="exactness OK; commensurability GAP (fillable); 'finite quotient' GAP (only isogeny is justified).",
                hypothesis_ledger="AR21 Prop 4.4 was proved under smooth-base assumptions; 1.2.5 says they are removable.",
                cross_statement="Downstream only isogeny is used."),
    alternate_readings=["'quotient by a finite subgroup' read as 'isogenous': holds",
                        "read literally: not proved"],
    prover_hint="unclear", prover_note="Prove the isogeny version: f.g. subgroups with equal Q-span are commensurable."))
ev20 = ("**Counterexample (non-projective case).** Take a non-algebraic elliptic K3 surface ($n=1$) with $NS_{\\mathbb Q}(X)=\\mathbb Q\\eta$ and "
        "$q(\\eta)=0$. Such surfaces exist: period very general in $\\eta^\\perp$, and a primitive isotropic nef class has $h^0\\ge2$ by "
        "Riemann–Roch, which gives an elliptic fibration over $\\mathbb P^1$. K3 surfaces are Kähler, so this is an irreducible hyperkähler "
        "manifold in the paper's sense (Cor 2.1.14 explicitly allows non-projective $X$). By Thm 2.1.6, $W_{\\mathbb Q}$ is the "
        "hyperplane $\\eta^\\perp$. $\\ker p|_{H^2(\\mathbb Q)}=NS_{\\mathbb Q}=\\mathbb Q\\eta\\subset W_{\\mathbb Q}$. "
        "So $\\dim_{\\mathbb Q}p(W_{\\mathbb Q})=20$ but $\\dim_{\\mathbb Q}p(H^2(X,\\mathbb Q))=21$. Script: `" + out_ce + "`. The $\\mathbb Q$-spans "
        "of $p(W_{\\mathbb Z})$ and $p(H^2(X,\\mathbb Z))$ differ, so (Def 2.2.6) $\\mathbb C/p(W_{\\mathbb Z})$, which is isogenous to $\\Sha^0$ "
        "(C21), is NOT isogenous to $\\mathbb C/p(H^2(X,\\mathbb Z))$. In general $W_{\\mathbb Q}=\\eta^\\perp$, so the theorem holds iff "
        "$NS_{\\mathbb Q}\\not\\subset\\eta^\\perp$. That is true for projective $X$ (an ample $h$ has $q(h,\\eta)>0$) and false whenever "
        "$NS_{\\mathbb Q}\\subset\\eta^\\perp$. The broken step is C23.")
rev.append(R(
    claim_id="C20", outcome="MISSING_HYPOTHESIS", error_detected=True, confidence=0.85, severity="critical",
    category="Missing hypothesis",
    defect_location="Theorem 2.2.7 statement (l. 264) and its proof, l. 282-284", exact_quote=Q20, evidence=ev20,
    missing_hypothesis="X projective, or more generally NS_Q(X) not contained in eta^perp (the proof uses: q restricted to NS_Q non-degenerate)",
    stated_elsewhere="Not stated for Thm 2.2.7. Standing assumption: hyperkähler = compact Kähler. Cor 2.1.14 says explicitly 'not necessarily projective'.",
    counterexample="Non-algebraic elliptic K3 with NS = Z eta, q(eta)=0: rank_Q p(W_Q)=20 but rank_Q p(H^2(Q))=21, so they are not isogenous.",
    checks=["checks/C23_degenerate_NS.py"],
    passes=dict(restate="For any Lagrangian fibration on an irreducible HK X (Kähler): Q-span p(W_Z) = Q-span p(H^2(X,Z)).",
                attack="NS_Q = Q eta isotropic: W_Q=eta^perp=T_Q; ranks 20 vs 21.",
                proof_steps="AR21 Prop 4.7 OK (C21); reduction OK; T_Q ⊂ W_Q OK (C22); ker p = NS_Q OK; p(H^2(Q))=p(T_Q) WRONG when NS_Q is degenerate (C23).",
                hypothesis_ledger="The proof needs NS_Q + NS_Q^perp = H^2(Q), which is not assumed.",
                cross_statement="Cor 2.2.8 depends on it (its conclusion survives)."),
    prover_hint="refute", prover_note="Witness: NS_Q = Q eta, q(eta)=0, ker p = NS_Q, W_Q = eta^perp; then dim p(W_Q) < dim p(H^2(Q))."))
rev.append(R(
    claim_id="C21", confidence=0.65,
    evidence=("Leray for $\\mathbb Z$: $W_{\\mathbb Z}=\\ker(H^2(X)\\to H^0(R^2\\pi_*\\mathbb Z))$ and $E_\\infty^{1,1}=\\ker(d_2:H^1(R^1)\\to H^3(B))$. "
              "With $H^3(B,\\mathbb Q)=0$ and $H^2(B,\\mathbb Q)=\\mathbb Q\\eta$, $H^1(R^1\\pi_*\\mathbb Z)\\cong W_{\\mathbb Z}/\\eta$ up to finite index, "
              "which is enough for an isogeny. $H^1(R^1\\pi_*\\mathcal O)\\cong H^{0,2}$ follows from the degenerate Leray sequence. "
              "[AR21] assumed a smooth base and no multiple fibres; the paper (1.2.5) says these assumptions are removable. "
              "GAP, not a finding."),
    passes=dict(restate="H^1(R^1 O) ≅ H^{0,2}; H^1(R^1 Z) ≅ W_Z/eta up to finite index; Sha^0 isogenous to H^{0,2}/p(W_Z).",
                attack="Integral torsion only affects equality on the nose.",
                proof_steps="Leray identification GAP (fillable); isogeny OK.",
                hypothesis_ledger="AR21 hypotheses not rechecked.", cross_statement="fine; failure is downstream in C23."),
    prover_hint="unclear", prover_note="Cited result; holds up to isogeny via Leray with H^3(B,Q)=0."))
rev.append(R(
    claim_id="C22", confidence=0.85,
    evidence=("Write $x=a\\sigma+b\\bar\\sigma+h$ with $h\\in H^{1,1}$. Then $q(x,\\sigma)=b\\,q(\\sigma,\\bar\\sigma)$ and "
              "$q(x,\\bar\\sigma)=a\\,q(\\sigma,\\bar\\sigma)$ with $q(\\sigma,\\bar\\sigma)>0$, so $x\\perp\\sigma,\\bar\\sigma$ iff $x\\in H^{1,1}$. "
              "Rational $(1,1)$ classes form $NS_{\\mathbb Q}$. Non-degeneracy of $q$ gives $NS^\\perp\\subset(W^\\perp)^\\perp=W_{\\mathbb Q}$. "
              "This also holds in the degenerate case, where it is an equality ($T=W=\\eta^\\perp$)."),
    checks=["checks/C23_degenerate_NS.py"],
    passes=dict(restate="(W_Q)^perp ⊂ NS_Q, hence T_Q ⊂ W_Q.", attack="degenerate NS: still holds.",
                proof_steps="all OK", hypothesis_ledger="BBF non-degeneracy, AR21 Lemma 3.5.", cross_statement="consistent"),
    prover_hint="prove", prover_note="Double orthogonal in a non-degenerate form plus Hodge decomposition."))
rev.append(R(
    claim_id="C23", outcome="PROOF_DEFECT", error_detected=True, confidence=0.88, severity="critical",
    category="Invalid inference", defect_location="proof of Theorem 2.2.7, l. 282-285", exact_quote=Q23,
    evidence=("From $\\ker p=NS_{\\mathbb Q}$: $p(T_{\\mathbb Q})=p(H^2(\\mathbb Q))$ iff $T_{\\mathbb Q}+NS_{\\mathbb Q}=H^2(\\mathbb Q)$ iff "
              "$NS_{\\mathbb Q}\\cap NS_{\\mathbb Q}^\\perp=0$, i.e. $q|_{NS}$ is non-degenerate. That is not automatic: $\\eta\\in NS_{\\mathbb Q}$ is "
              "isotropic, and if $NS_{\\mathbb Q}=\\mathbb Q\\eta$ (non-algebraic elliptic K3) then $NS+NS^\\perp=\\eta^\\perp\\ne H^2$. "
              "Script: `" + out_ce + "`. The step is correct for projective $X$, where Hodge index gives $NS$ signature $(1,\\rho-1)$. "
              "The paper does not assume projectivity here."),
    missing_hypothesis="q restricted to NS_Q(X) non-degenerate (e.g. X projective)",
    stated_elsewhere="not stated; Cor 2.1.14 explicitly allows non-projective X",
    counterexample="K3 lattice ⊗ Q, NS_Q = Q eta with q(eta)=0, ker p = NS_Q: dim p(H^2(Q)) = 21 but dim p(T_Q) = 20.",
    checks=["checks/C23_degenerate_NS.py"],
    passes=dict(restate="p: H^2(Q)->C Q-linear, ker p = NS_Q, T_Q = NS_Q^perp for non-degenerate q: p(T_Q) = p(H^2(Q)).",
                attack="NS_Q degenerate: fails (computed).",
                proof_steps="ker p = NS_Q OK; 'therefore p(H^2)=p(T_Q)' WRONG without non-degeneracy of q|NS.",
                hypothesis_ledger="The unstated assumption is H^2 = NS + NS^perp.",
                cross_statement="Thm 2.2.7 (C20) fails in the degenerate case."),
    alternate_readings=["If NS_Q is implicitly assumed non-degenerate (projective X), the step is correct."],
    prover_hint="refute",
    prover_note="Abstract witness: V=Q^2, q hyperbolic, N=span(e1) isotropic, p with kernel N: N^perp=N, so p(N^perp)=0 but p(V) is nonzero."))
rev.append(R(
    claim_id="C24", confidence=0.7,
    evidence=("The statement is true even where Thm 2.2.7 fails. $\\Sha^0$ is isogenous to $\\mathbb C/p(W_{\\mathbb Z})$ (C21), whose torsion is "
              "$p(W_{\\mathbb Q})/p(W_{\\mathbb Z})$. $W_{\\mathbb R}=\\eta^\\perp_{\\mathbb R}\\ni\\mathrm{Re}\\,\\sigma,\\mathrm{Im}\\,\\sigma$, so "
              "$p(W_{\\mathbb R})=H^{0,2}$, and $W_{\\mathbb Q}$ is dense in $W_{\\mathbb R}$. So torsion is dense, and density is preserved by isogeny. "
              "The paper's proof goes through Thm 2.2.7, which fails for non-projective $X$ with $NS_{\\mathbb Q}\\subset\\eta^\\perp$ (C20/C23). "
              "It is repairable by using $W$ in place of $H^2$."),
    passes=dict(restate="Torsion is dense in Sha^0.", attack="degenerate NS: still dense.",
                proof_steps="reduction via Thm 2.2.7 GAP (dependency false in general, repairable); rest OK.",
                hypothesis_ledger="relies on Thm 2.2.7.", cross_statement="inherits the C20 defect in its proof, not in its conclusion."),
    prover_hint="prove", prover_note="Use Sha^0 ~ C/p(W_Z) with p(W_R)=C and W_Q dense in W_R."))
json.dump({"reviews": rev}, open(os.path.join(AD, 'audit', 'adversary_B03.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", len(rev))
