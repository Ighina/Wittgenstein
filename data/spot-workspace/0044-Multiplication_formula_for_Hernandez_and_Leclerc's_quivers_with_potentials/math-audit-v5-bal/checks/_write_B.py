import json, os
AUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(os.path.dirname(AUD), "paper.md"), encoding="utf-8").read()


def q(s):
    assert s in paper, s
    return s


R = []
R.append(dict(
    claim_id="C09", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.5, severity=None,
    category=None, defect_location=None, exact_quote=None,
    evidence=(
        "Literal reading: Def 2.2 defines $M[a,b]$ only for $i$-boxes ($i_a=i_b$), so $M[a,0]$ is undefined "
        "for every $a<0$ with $i_a\\ne i_0$, and Lemma 4.4 (cited in the proof, l.596) only covers $i$-boxes. "
        "Charitable reading: the summands are meant to be $M[a,0\\}=M[a,0(i_a)^-]$. That notation is introduced at "
        "l.182 and never used anywhere else. Under that reading every $[a,0\\}$ is an $i$-box and any two commute: "
        "for $a_1<a_2<0$, $a_1^-<a_1<a_2\\le 0(i_{a_2})^-=b_2\\le 0<b_1^+$. So rigidity follows from Lemma 4.4 (C29) "
        "plus additivity of Ext. Gaps (fillable or inherited): (i) $M^{-\\infty}$ is an infinite direct sum, so "
        "$\\mathrm{Ext}^1(\\bigoplus X_a,\\bigoplus Y_b)=\\prod_a\\mathrm{Ext}^1(X_a,\\bigoplus_b Y_b)$, and pulling "
        "$\\bigoplus_b$ out needs finitely presented $X_a$, which is not argued; (ii) [KKOP24, Thm 7.20] is invoked "
        "for 'tilting', which rigidity does not need; (iii) the result inherits every defect of Lemma 4.4, whose "
        "proof rests on C30 (a false identity) and C31 (a reversed presentation). Side note: under Def 2.2, $M[a,a]$ "
        "is the kernel of a generic (hence invertible) endomorphism of $I_{(i_a,p_a)}$, i.e. $0$, so the summands "
        "with $a=0(i_a)^-$ vanish."),
    missing_hypothesis=None,
    stated_elsewhere="l.182 defines $[a,b\\}:=[a,b(i_a)^-]$, presumably the intended box",
    counterexample=None, checks=[],
    passes=dict(
        restate="For xi-adapted admissible c, Ext^1_A(M^{-inf},M^{-inf})=0 with M^{-inf}=sum_{a<0} M[a,0] (read: M[a,0}).",
        attack="Literal M[a,0] is undefined off i_a=i_0; under the [a,0} reading all boxes pairwise commute (checked by hand).",
        proof_steps="Lemma 4.4 on [a1,0},[a2,0}: OK under the charitable reading / GAP literally; Ext of an infinite sum: GAP; KKOP 7.20 tilting: irrelevant to rigidity.",
        hypothesis_ledger="xi-adapted: used only through KKOP citations; finite presentation of the summands: used implicitly.",
        cross_statement="Depends on C29, which depends on C30 (refuted) and C31 (defective)."),
    alternate_readings=["M[a,0] literal (undefined for i_a != i_0): statement ill-formed",
                        "M[a,0} = M[a,0(i_a)^-]: plausibly true given Lemma 4.4"],
    prover_hint="unclear",
    prover_note="Not formalisable (module category of A); informally, reduce to pairwise commuting of the [a,0} boxes plus Lemma 4.4.",
    new_claim_suggested=None))

R.append(dict(
    claim_id="C10", outcome="PROOF_DEFECT", error_detected=True, confidence=0.7, severity="critical",
    category="Cross-statement inconsistency",
    defect_location="Theorem 2.3, second assertion (l.200) and its proof (l.596)",
    exact_quote=q("the Gabriel quiver \\( Q^{-\\infty} \\) of the endomorphism ring \\( \\text{End}_A(M^{-\\infty}) \\) equals \\( Q_{GLS} \\)."),
    evidence=(
        "(1) The vertex sets cannot match. $Q_{GLS}$ is 'the quiver structure on $\\mathbb{Z}$' (l.169). The vertices "
        "of the Gabriel quiver of $\\mathrm{End}_A(M^{-\\infty})$ are the isoclasses of indecomposable summands of "
        "$M^{-\\infty}=\\bigoplus_{a\\in\\mathbb{Z}_{<0}}M[a,0]$, so they are indexed by at most $\\mathbb{Z}_{<0}$. "
        "Even the restricted quiver $Q^-_{GLS}(c)$ (l.178) lives on $\\mathbb{Z}_{\\le 0}$, which includes the vertex $0$; "
        "there is no summand $M[0,0]$ because the sum is over $a<0$. Moreover, under Def 2.2 $M[a,a]=0$ (the kernel "
        "of an invertible generic endomorphism), so under the $[a,0\\}$ reading the summands with $a=0(i_a)^-$ vanish "
        "and more vertices disappear. (2) The proof is the single sentence 'It is directly deduced from "
        "[BIRS09, Theorem II.4.1]'. That theorem computes the quiver of the endomorphism algebra of a cluster-tilting "
        "object in the 2-CY Frobenius category $\\mathrm{Sub}\\,\\Lambda_w$ over a preprojective algebra. It says "
        "nothing about modules over the Jacobian algebra $A=\\mathbb{C}\\Gamma^-/J$, and the paper itself says (l.7) "
        "that the relation between that endomorphism ring and the Jacobian algebra is unknown. No transfer argument "
        "is given, so the second half of Theorem 2.3 is both mis-stated and unsupported."),
    missing_hypothesis=None, stated_elsewhere=None,
    counterexample="Vertex count: Q_GLS has vertex set Z (l.169), End_A(M^{-inf}) at most Z_{<0}; Q^-_GLS is on Z_{<=0} (l.178), which still contains 0.",
    checks=[],
    passes=dict(
        restate="The Gabriel quiver of End_A(sum_{a<0}M[a,0]) equals Q_GLS(c).",
        attack="Compare vertex sets: Z vs Z_{<0}; nothing in the paper restricts Q_GLS.",
        proof_steps="'directly deduced from BIRS09 II.4.1': WRONG/GAP (different category, no transfer argument).",
        hypothesis_ledger="xi-adapted is not used; indecomposable, pairwise non-isomorphic summands are used implicitly but not shown.",
        cross_statement="Conflicts with l.169 (Q_GLS on Z), l.178 (Q^-_GLS on Z_{<=0}) and Def 2.2 (M[a,a]=0)."),
    alternate_readings=["Q_GLS meant as Q^-_GLS: still off by vertex 0, and unproved",
                        "Q_GLS as the full quiver on Z: false"],
    prover_hint="refute", prover_note="Vertex-set mismatch Z vs Z_{<0}; only that count is formalisable.",
    new_claim_suggested=None))

R.append(dict(
    claim_id="C11", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.88, severity=None,
    category=None, defect_location=None, exact_quote=None,
    evidence=(
        "Standard. For finite-dimensional $M_1,M_2$, let $\\mathbb{C}^*$ act by scalars on $M_2$ inside "
        "$M_1\\oplus M_2$. The fixed locus of $\\mathrm{Gr}_e(M_1\\oplus M_2)$ is "
        "$\\bigsqcup_{e_1+e_2=e}\\mathrm{Gr}_{e_1}M_1\\times\\mathrm{Gr}_{e_2}M_2$, so $\\chi$ is multiplicative (DWZ10). "
        "Point-count check on $A_2$ (`checks/C11_F_multiplicative.py`): all six pairs from $\\{S_1,S_2,P_1\\}$ satisfy "
        "the identity, e.g. P1,P1 gives `v1**2*v2**2 + 2*v1*v2**2 + 2*v1*v2 + v2**2 + 2*v2 + 1` on both sides; output "
        "`all equal: True`. The only implicit hypothesis is finite-dimensionality, which l.211 imposes on F_M."),
    missing_hypothesis=None, stated_elsewhere="l.211: F_M is defined for finite-dimensional M",
    counterexample=None, checks=["checks/C11_F_multiplicative.py"],
    passes=dict(restate="For f.d. A-modules M1,M2: F_{M1}F_{M2}=F_{M1+M2}.",
                attack="Small A2 cases by point counting: all pass.",
                proof_steps="Cited DWZ10; the torus-action argument is OK.",
                hypothesis_ledger="finite-dimensional (stated at l.211)",
                cross_statement="Consistent with (3.1)."),
    alternate_readings=[], prover_hint="prove",
    prover_note="Torus-fixed-point decomposition of Gr_e(M1+M2); not in Mathlib.", new_claim_suggested=None))

R.append(dict(
    claim_id="C12", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85, severity="critical",
    category="Counterexample",
    defect_location="Section 3.2, display (3.2) (l.237-240); inherited from Proposition 2.1 / (2.5) (l.108-119)",
    exact_quote=q("\\operatorname{Ext}^1_A(M_1, M_2) \\cong D\\operatorname{Ext}^1_A(M_2, M_1) \\tag{3.2}"),
    evidence=(
        "Take $\\mathfrak{g}=\\mathfrak{sl}_2$ ($n=1$, simply-laced, $b_{11}=2$). Then $\\widetilde Q$ has one vertex and "
        "the loop $\\epsilon$, relations (1),(2) are vacuous, and $\\widetilde\\Pi=k[\\epsilon]$ with "
        "$\\deg\\epsilon=(2,0)$. $\\Gamma$ is the line $(1,r)\\to(1,r+2)$. There are no cycles with $i\\ne j$, so $S=0$, "
        "$J=0$, and $A$ is the path algebra of the linear quiver $\\cdots\\to(1,-4)\\to(1,-2)\\to(1,0)$, which is "
        "hereditary. For simples, $\\dim\\mathrm{Ext}^1_A(S_{-2},S_0)=1$ but $\\mathrm{Ext}^1_A(S_0,S_{-2})=0$. "
        "The locally-free hypothesis of Prop 2.1 does not help: every module is free over $\\Pi(1)=k$, and over "
        "$\\Pi(2)$ the locally free modules are length-2 intervals, which are asymmetric too. Output of "
        "`checks/C12_ext_asymmetry_A1.py`:\n```\nl=1 (every module free over Pi(1)=k): simples S_v = interval(v,1)\n"
        "  dim Ext1(S_-2,S_0) = 1,  dim Ext1(S_0,S_-2) = 0\nl=2: locally free modules = intervals of length 2\n"
        "  [-6,-4] vs [-4,-2]: dim Ext1(M,N)=1, dim Ext1(N,M)=0\n```\n"
        "Why it fails: GLS17's symmetry $\\mathrm{Ext}^1_\\Pi(M,N)\\cong D\\mathrm{Ext}^1_\\Pi(N,M)$ is a statement about "
        "ungraded Ext. $A$-mod is equivalent to the graded category $\\widetilde\\Pi$-gmod (2.4), and graded Ext is "
        "a single graded piece, so the duality only holds up to a degree shift. In the example, the ungraded "
        "$\\mathrm{Ext}^1_{k[\\epsilon]}(k,k)$ is 1-dimensional both ways, but the relevant graded pieces are $1$ and "
        "$0$. (3.2) is used to identify $E(M_1,M_2)$ with $\\mathrm{Ext}^1_A$ (l.242), in (3.16)/(3.17) and in "
        "Prop 4.3. The defect originates in Prop 2.1 (C04)."),
    missing_hypothesis=None,
    stated_elsewhere="Prop 2.1 (l.108) adds local freeness, which does not rescue the claim (the counterexample is locally free)",
    counterexample="sl_2: A = path algebra of ...->(1,-2)->(1,0); M1=S_(1,-2), M2=S_(1,0): dim Ext^1(M1,M2)=1, dim Ext^1(M2,M1)=0. Both are Phi of Pi~-modules that are free over Pi(1)=k.",
    checks=["checks/C12_ext_asymmetry_A1.py"],
    passes=dict(
        restate="For A-modules M1,M2: Ext^1_A(M1,M2) is isomorphic to D Ext^1_A(M2,M1) (in particular, equal dimensions).",
        attack="Smallest case sl_2: A is a hereditary linear quiver, and Ext between adjacent simples is one-sided.",
        proof_steps="'Using isomorphism (2.4)' + GLS17's ungraded symmetry -> graded symmetry: WRONG (the degree shift is lost); dropping the local-freeness hypothesis of Prop 2.1: GAP, but irrelevant because the locally free case fails too.",
        hypothesis_ledger="No hypotheses stated; Prop 2.1's local freeness is dropped; neither suffices.",
        cross_statement="Same defect as Prop 2.1 (2.5); it feeds the E(M1,M2) identification (l.242), (3.16) and Prop 4.3."),
    alternate_readings=["arbitrary f.d. modules: false", "locally free modules (Prop 2.1): still false",
                        "ungraded Ext over Pi: true by GLS17, but that is not Ext_A"],
    prover_hint="refute",
    prover_note="Witness: sl_2, A = kQ for the linear quiver (1,-2)->(1,0), simples S_{-2},S_0; Ext^1 dims 1 vs 0 via the Euler form of a hereditary algebra.",
    new_claim_suggested=None))

R.append(dict(
    claim_id="C29", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.45, severity=None,
    category=None, defect_location=None, exact_quote=None,
    evidence=(
        "The statement is the expected $A$-module analogue of [KKOP24, Thm 4.21]. The proof runs: "
        "(a) $\\chi_q^-(\\mathcal M[a,b])=z^gF_M$ for a rigid $M$; "
        "(b) the dominant monomial is $z_{i_a,p_a}/z_{i_b,p_b}$ (C30); (c) $g=e_a-e_b$ and $M=M[a,b]$ (C31); "
        "(d) KKOP24 Thm 4.21: $\\mathcal M[a_1,b_1]\\otimes\\mathcal M[a_2,b_2]$ is simple; (e) Prop 4.3 then gives "
        "Ext$=0$. Step (b) is false as written: by C30 the LHS runs over $(p_a,p_b]$ and the RHS over $[p_a,p_b)$, "
        "and both differ from KKOP's $[p_a,p_b]$. Step (c) reverses the injective presentation relative to the "
        "paper's own convention (C31). So the identification of KKOP's $\\mathcal M[a,b]$ with the paper's $M[a,b]$ "
        "is not established; the argument actually controls a module attached to a shifted box. Shifted commuting "
        "boxes in an adapted sequence typically still commute, so I could not turn this into a counterexample to the "
        "lemma. Step (e) rests on Prop 4.3 (C27), whose forward-direction proof ('$F_T=2F_T$') is unconvincing, and "
        "it gives Ext in one order only; the other order would need (3.2), which is false (C12). The proof defects "
        "are reported on C30 and C31."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C30_telescoping.py"],
    passes=dict(
        restate="Commuting i-boxes [a1,b1],[a2,b2] (a1^-<a2<=b2<b1^+ or symmetric) => Ext^1_A(M[a1,b1],M[a2,b2])=0.",
        attack="Degenerate case a=b: by Def 2.2 M[a,a]=0, so the claim holds trivially; no counterexample is constructible without computing A-modules.",
        proof_steps="(a) cited: GAP; (b) WRONG (C30); (c) WRONG orientation (C31); (d) cited: OK; (e) Prop 4.3: GAP.",
        hypothesis_ledger="'Commuting' is used only via KKOP 4.21; the cluster-monomial status of determinantal modules comes from KKOP.",
        cross_statement="Ext_{\\mathcal A} is written for Ext_A (notation). The proof relies on C30/C31 index bookkeeping that conflicts with Thm 4.1 and l.601."),
    alternate_readings=[], prover_hint="unclear",
    prover_note="Not formalisable; the true statement likely needs M[a,b] re-indexed to match KKOP's determinantal modules.",
    new_claim_suggested=None))

R.append(dict(
    claim_id="C30", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.92, severity="minor",
    category="Algebraic manipulation",
    defect_location="proof of Lemma 4.4, first display (l.576-578)",
    exact_quote=q("\\prod_{k, p_a < p_a + k b_i \\leq p_b} Y_{i, p_a + k b_i} = z_{i_a, p_a} / z_{i_b, p_b}"),
    evidence=(
        "Take $z_{i,r}=\\prod_{k\\ge0,\\,r+2k\\le0}Y_{i,r+2k}$ (l.461, $b_{ii}=2$) and $p_a<p_b\\le0$. Admissibility gives "
        "$p_{s^+}=p_s+2$, so $p_b-p_a\\in2\\mathbb{Z}_{>0}$ for an $i$-box with $a<b$. The ratio telescopes to "
        "$z_{i,p_a}/z_{i,p_b}=\\prod_{p_a\\le r<p_b}Y_{i,r}$: it includes $p_a$ and excludes $p_b$. The LHS runs over "
        "$p_a<r\\le p_b$. Smallest witness: $p_a=-2,p_b=0$ gives LHS $=Y_{i,0}$ and RHS $=Y_{i,-2}Y_{i,0}/Y_{i,0}=Y_{i,-2}$. "
        "`checks/C30_telescoping.py`:\n```\nfailures: 30 of 36\n"
        "p_a=-14 p_b=-10  LHS indices [-12, -10]  RHS indices [-14, -12]\n"
        "b_i=1 reading, p_a=-2,p_b=0: [-1, 0] vs [-2]\n```\n"
        "The 6 non-failures are exactly the cases $p_a=p_b$, where both sides are empty. Neither side is KKOP's "
        "dominant monomial of $\\mathcal M[a,b]$, which runs over all occurrences $a\\le k\\le b$, i.e. over "
        "$p_a\\le r\\le p_b$ ($=z_{i,p_a}/z_{i,p_b+2}$). The display is load-bearing: C31 reads $g=e_a-e_b$ off its "
        "RHS, and that is how the proof identifies $\\mathcal M[a,b]$ with $M[a,b]$."),
    missing_hypothesis=None, stated_elsewhere=None,
    counterexample="p_a=-2, p_b=0 (an i-box with b=a^+): LHS = Y_{i,0}, RHS = Y_{i,-2}.",
    checks=["checks/C30_telescoping.py"],
    passes=dict(
        restate="For p_a<p_b<=0 of equal parity: prod_{p_a<r<=p_b, r=p_a mod 2} Y_{i,r} = z_{i,p_a}/z_{i,p_b}.",
        attack="Exhaustive over p_b in [-10,0], p_a in [p_b-10,p_b]: fails whenever p_a<p_b.",
        proof_steps="Telescoping: WRONG endpoint (the half-open interval is open on the wrong side).",
        hypothesis_ledger="b_i=b_ii=2 assumed (notation.md); the failure persists with b_i=1.",
        cross_statement="KKOP's dominant monomial of M[a,b] is the product over [p_a,p_b]; Thm 4.1's KR prefactor has the RHS form z_low/z_high."),
    alternate_readings=["b_i=2: false", "b_i=1: false (the LHS then has odd indices outside W)"],
    prover_hint="refute", prover_note="Witness p_a=-2, p_b=0: multisets {0} vs {-2}.", new_claim_suggested=None))

R.append(dict(
    claim_id="C31", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
    category="Cross-statement inconsistency",
    defect_location="proof of Lemma 4.4, l.579-588",
    exact_quote=q("Following [DWZ10], \\( M \\) is the generic kernel of \\( I_{i_a, p_a} \\to I_{i_b, p_b} \\to 0 \\), which is equal to \\( M[a, b] \\) by our definition."),
    evidence=(
        "The paper's own convention for reading a module off its $g$-vector is $0\\to M\\to I_1^{g^-}\\to I_2^{g^+}\\to0$ "
        "(l.601): the injective containing $M$ is indexed by the negative entries of $g$, and the target by the "
        "positive entries. This is also DWZ10's convention. With $g=+1$ at $a$ and $-1$ at $b$ (l.581-586), this "
        "gives $M=\\ker(I_{(i_b,p_b)}\\to I_{(i_a,p_a)})$, the opposite of the stated $I_{i_a,p_a}\\to I_{i_b,p_b}$. "
        "Theorem 4.1 (HL16 4.8) confirms the orientation. $K^{(i)}_{k,r}=\\ker(I_{i,r}\\to I_{i,r-2k})$ (l.471) has "
        "prefactor $\\prod_{s=1}^kY_{i,r-(2s-1)}=z_{i,r-2k+1}/z_{i,r+1}$, so $+1$ sits at the lower index (the target) "
        "and $-1$ at the higher index (the source). For an $i$-box $p_a<p_b$, so $e_a-e_b$ has $+1$ at the lower index, "
        "and the module must be the kernel of a map out of $I_{(i_b,p_b)}$. Further, l.190 writes "
        "$M[a,b]=\\Phi(q^{p_a}K_{(p_a-p_b)/2})$, whose index is negative, while $K_k$ is defined only for "
        "$k\\in\\mathbb{Z}_{>0}$ (l.473). So '$=M[a,b]$ by our definition' does not follow: either Def 2.2 has the "
        "wrong orientation, or the module in the proof is not $M[a,b]$. In addition, the $g$-vector is read off the "
        "RHS of C30, which is wrong by one endpoint. For $a=b$ (allowed, since an $i$-box has $a\\le b$) the case "
        "table assigns both $+1$ and $-1$ to the same index."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
    passes=dict(
        restate="g(M[a,b]) = e_a - e_b, and the rigid module with this g is the generic ker(I_{(i_a,p_a)}->I_{(i_b,p_b)}) = M[a,b].",
        attack="Orientation test against l.601 and Thm 4.1/l.471: reversed.",
        proof_steps="g from the proof of HL16 4.16: GAP (inherits the C30 endpoint error); DWZ10 presentation: WRONG orientation; '=M[a,b] by definition': WRONG unless Def 2.2 is also reversed; a=b case: ill-defined.",
        hypothesis_ledger="p_a<p_b for a<b (admissibility (1)) is what makes the orientation matter.",
        cross_statement="Conflicts with l.601 (I^{g^-}->I^{g^+}), l.471 (I_{i,m}->I_{i,m-2k}) and l.190/473 (K_k only for k>0)."),
    alternate_readings=["If g is read with the opposite sign convention, l.601 must flip too, and then Thm 4.1's prefactor would have to be z_high/z_low, which it is not"],
    prover_hint="refute",
    prover_note="Orientation bookkeeping: with g=e_a-e_b and the paper's convention 0->M->I^{g^-}->I^{g^+}, M = ker(I_b -> I_a).",
    new_claim_suggested=None))

R.append(dict(
    claim_id="C33", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.65, severity=None,
    category=None, defect_location=None, exact_quote=None,
    evidence=(
        "This cites HL16 Thm 5.1 / Conj 5.2 and attributes the conjectural part to KKOP24, which matches the "
        "literature. Notational issues, not findings: (i) '$(i,r)\\in Y^-$' indexes pairs by a set of variables "
        "($W^-$ is meant). (ii) The target is written as the polynomial ring $\\mathbb{Z}[Y_{i,r}]$, but truncated "
        "$q$-characters have negative exponents. For $\\mathfrak{sl}_2$, $\\chi_q(L(Y_{1,-2}))=Y_{1,-2}+Y_{1,0}^{-1}$ "
        "(by (4.2), $A_{1,-1}=Y_{1,-2}Y_{1,0}$), and truncation to $W^-$ keeps $Y_{1,0}^{-1}$. So the Laurent ring "
        "$\\mathbb{Z}[Y^{\\pm1}_{i,r}]$ is meant, as in HL. (iii) $\\mathcal{C}^-$ is described at l.438 via "
        "'$(i,a)\\in\\Gamma^-$'. None of these changes the content."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
    passes=dict(
        restate="L(m)->chi_q^-(m) is an injective ring hom K_0(C^-)->Z[Y^{+-1}] with image the cluster algebra; cluster monomials = chi_q^- of real simples (KKOP24).",
        attack="sl_2 fundamental module: its truncated q-character is not a polynomial, so the codomain is mis-typed (notation).",
        proof_steps="Cited; no proof.", hypothesis_ledger="none",
        cross_statement="Used by Prop 4.3 and Lemma 4.4 through the cluster monomial <-> real simple correspondence."),
    alternate_readings=["codomain is the polynomial ring (literal): the image is not contained in it",
                        "codomain is the Laurent ring (intended): matches HL16"],
    prover_hint="unclear", prover_note="Citation only; not formalisable.", new_claim_suggested=None))

json.dump({"reviews": R}, open(os.path.join(AUD, "audit", "adversary_B.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("written", len(R))
