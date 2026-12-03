import json, io, os
here = os.path.dirname(os.path.abspath(__file__))
audit = os.path.dirname(here)
paper = io.open(os.path.join(os.path.dirname(audit), 'paper.md'), encoding='utf-8').read()


def R(**k):
    base = dict(outcome=None, error_detected=False, confidence=0.0, severity=None, category=None,
                defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, checks=[], passes={},
                alternate_readings=[], prover_hint="unclear", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    return base


revs = []
revs.append(R(
    claim_id="C33", outcome="NO_DEFECT_FOUND", confidence=0.88,
    evidence=r"Splitting the dual sequence $0\to \mathrm{coker}^\vee\to S_2^\vee\to S_1^\vee\to\ker^\vee\to0$ through the image $I$ and applying additivity (Prop 2.18, torsion case) to both short exact pieces gives $\mu(\ker^\vee)-\mu(\mathrm{coker}^\vee)=\mu(S_1^\vee)-\mu(S_2^\vee)$. Script: `C33: mu(k^)-mu(c^) - (mu(S1^)-mu(S2^)) = 0`. The sign is right. Torsionness of $S(E_i/K_\infty)^\vee$ is asserted, not proved; that is standard for the unramified $\mathbb Z_p$-extension and not flagged. $I$ and $\ker^\vee$ are torsion as a submodule and a quotient of a torsion module.",
    checks=["checks/C33_C36_C39_bookkeeping.py"],
    passes={"restate": "From 0->ker f1->S1->S2->coker f1->0 with S_i^dual torsion: mu(ker^dual)-mu(coker^dual)=mu(S1^dual)-mu(S2^dual).",
            "attack": "Sign and orientation of the dual sequence checked symbolically.",
            "proof_steps": "dualise OK; split at image OK; additivity x2 OK",
            "hypothesis_ledger": "Torsion of S_i^dual is used for equality in Prop 2.18. It is asserted at l.586 without proof (GAP, standard).",
            "cross_statement": "Consistent with the sign used later: mu(S2)-mu(S1)=mu(coker^dual)-mu(ker^dual)."},
    prover_hint="prove",
    prover_note="Integer bookkeeping: two additivity hypotheses for the split short exact sequences, then linarith."))
revs.append(R(
    claim_id="C34", outcome="MISSING_HYPOTHESIS", error_detected=True, confidence=0.85,
    severity="critical", category="Cross-statement inconsistency",
    defect_location="statement of Theorem 5.1 (l. 590) vs Theorem 1.6 (l. 56) and proof (l. 617, 634, 640)",
    exact_quote="Also assume that H^1_fl(K_∞, E_i[p^∞]) = 0, for i = 1, 2.",
    missing_hypothesis="H^2_fl(K_∞, E_i[p^∞]) = 0 for i = 1, 2 (weak-Leopoldt analogue)",
    stated_elsewhere="Theorem 1.6 (l. 56) and Remark 1.7 state H^2_fl(K_∞,E_i[p^∞])=0. The proof invokes it at l. 617, 634 and 640. Theorem 5.1 itself prints H^1_fl.",
    evidence=r"The printed hypothesis is $H^1_{fl}(K_\infty,E_i[p^\infty])=0$, but Theorem 1.6 (stated to be Theorem 5.1) assumes $H^2_{fl}=0$. The proof never uses an $H^1$-vanishing. It uses $H^2_{fl}(K_\infty,E_1[p^\infty])=0$ (l. 617) and $H^2_{fl}(K_\infty,E_2[p^\infty])=0$ (l. 634, 640), and these are not hypotheses of the theorem as printed. Under the printed hypothesis the statement degenerates. By (1), $S(E_i/K_\infty)\subset H^1_{fl}(K_\infty,E_i[p^\infty])=0$, so the LHS is $0$ and the theorem would only assert $\mathrm{ord}_p\chi_{fl}(\mathrm{Spec}K,A)=0$. Moreover, $H^1_{fl}(K_\infty,E_1[p^\infty])=0$ makes $H^1_{fl}(K_\infty,A)$ a quotient of the finite group $E_2[p^\infty](K_\infty)$. But $H^1_{fl}$ of a non-trivial $p$-group scheme over the char-$p$ field $K_\infty$ is infinite (Artin–Schreier/Kummer), so the printed hypothesis is very likely never satisfied. Independently of the hypothesis, the proof has the defects reported on C35 (finite ker/coker would force $\mu$-equality) and C38 ($\ker f_4=\mathrm{coker} f_4=0$ unjustified). It also has a harmless $E_1/E_2$ swap in (11) (C39).",
    passes={"restate": "E1,E2 non-isotrivial, phi of degree p^r, [printed] H^1_fl(K_inf,E_i[p^inf])=0 => mu(S(E2)^dual)-mu(S(E1)^dual)=ord_p chi_fl(Spec K, ker phi).",
            "attack": "The printed H^1 hypothesis forces S(E_i/K_inf)=0, so the statement degenerates and is likely vacuous.",
            "proof_steps": "C33 OK; C35 WRONG (finiteness); C36 OK; C37 cited (GAP); C38 WRONG (ker f4=coker f4=0); C39 minor slip; C40 OK; final Remark 2.20 step OK modulo the above",
            "hypothesis_ledger": "Printed H^1_fl=0: never used. Used but not assumed: H^2_fl(K_inf,E_i[p^inf])=0 (l.617,634,640); torsion of S^dual (l.586); finiteness of chi(Gamma,H^i_fl(K_inf,A)).",
            "cross_statement": "Thm 1.6 (l.56) says H^2; Thm 5.1 (l.590) says H^1."},
    alternate_readings=["Reading H^1 as a typo for H^2 (as in Thm 1.6) removes the hypothesis mismatch, but the proof still fails at C35 and C38."],
    prover_hint="unclear",
    prover_note="Flat cohomology is not formalisable; settle informally. The printed hypothesis is inconsistent with Thm 1.6 and with the proof."))
revs.append(R(
    claim_id="C35", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85,
    severity="critical", category="Invalid inference",
    defect_location="proof of Theorem 5.1, first paragraph (l. 598) and the claim at l. 604",
    exact_quote="We start by showing that ker(f₁) and coker(f₁) are both finite and therefore annihilated by a power of p.",
    evidence=r"If $\ker f_1$ and $\mathrm{coker} f_1$ were finite, the proof's own tools would make the theorem trivial. For finite $M$, $\chi(\Gamma,M)=1$; this is C40, the proof's own fact at l. 647. Script: $\#\ker(\gamma-1)=\#\mathrm{coker}(\gamma-1)$ for random endomorphisms of $(\mathbb Z/p^k)^n$, all cases pass. Howson's $\mu$ of a finite module is also $0$. So $\chi(\Gamma,\mathrm{coker} f_1)/\chi(\Gamma,\ker f_1)=1$ and, by C33, $\mu(S(E_2)^\vee)=\mu(S(E_1)^\vee)$. The theorem would then force $\mathrm{ord}_p\chi_{fl}(\mathrm{Spec}K,A)=0$ for every such isogeny, contradicting the paper's stated application (l. 62: positive $\mathrm{ord}_p\chi_{fl}$ gives positive $\mu$). The same holds for $f_2$: finite $\ker f_2,\mathrm{coker} f_2$ give ratio 1, and with (11) and Remark 2.20 that yields $\chi_{fl}=1$. The finiteness of $\ker f_2$ is also false in general. $\ker f_2$ is the quotient of $H^1_{fl}(K_\infty,A)$ by the image of the finite group $E_2[p^\infty](K_\infty)$, and $H^1_{fl}$ of a non-trivial $p$-group scheme over the char-$p$ field $K_\infty$ is infinite (e.g. $K_\infty/\wp K_\infty$ for $\mathbb Z/p$, $K_\infty^*/K_\infty^{*p}$ for $\mu_p$). The proof never proves the finiteness it claims for $i=2,3$. Repair: what is needed, and true since $\hat\varphi\varphi=[p^r]$, is that $\ker f_1,\mathrm{coker} f_1$ are cofinitely generated, killed by a power of $p$, and have finite $\Gamma$-cohomology. They need not be finite.",
    checks=["checks/C40_finite_chi.py"],
    passes={"restate": "ker f1, coker f1 finite; mu difference = ord_p chi(coker f1)/chi(ker f1); via snake on (9) reduce to finiteness of ker/coker f2, f3.",
            "attack": "finite => chi=1 and mu=0 => the theorem forces ord_p chi_fl=0: internal contradiction",
            "proof_steps": "snake sequence OK; 'finite => annihilated by p^n' OK; finiteness of ker/coker f_i (i=2,3) asserted, never proved, false for f2 (WRONG); reduction to chi ratio OK only for p-power-torsion (not finite) modules",
            "hypothesis_ledger": "No hypothesis gives finiteness of H^1_fl(K_inf,A).",
            "cross_statement": "Conflicts with C40 (chi(finite)=1), C33, the non-trivial RHS of Thm 5.1, and l.62."},
    prover_hint="refute",
    prover_note="Refute at the bookkeeping level: finite ker/coker => chi ratio 1 => mu difference 0, which contradicts a non-zero RHS."))
revs.append(R(
    claim_id="C36", outcome="NO_DEFECT_FOUND", confidence=0.85,
    evidence=r"The six-term exact sequence $0\to k_1\to k_2\to k_3\to c_1\to c_2\to c_3\to0$ with multiplicative $\chi$ gives $\chi(c_1)/\chi(k_1)=(\chi(c_2)/\chi(k_2))(\chi(k_3)/\chi(c_3))$. Script: `C36: lhs - paper = 0`. The pointer 'equation (5)' is wrong: (5) at l. 133 is a flat-cohomology sequence over $U$. The relation actually comes from the snake sequence and multiplicativity of $\chi$, so this is a cross-reference slip only. Multiplicativity needs every $\chi$ to be defined (finite $\Gamma$-cohomology), and the paper does not establish that (see C35).",
    checks=["checks/C33_C36_C39_bookkeeping.py"],
    passes={"restate": "Alternating-product identity along the snake sequence.", "attack": "Symbolic check.",
            "proof_steps": "OK", "hypothesis_ledger": "Needs chi defined for all six terms (unproved).",
            "cross_statement": "Wrong reference to eq. (5)."},
    prover_hint="prove",
    prover_note="Linear arithmetic on log-orders with the alternating-sum-zero hypothesis."))
revs.append(R(
    claim_id="C37", outcome="NO_DEFECT_FOUND", confidence=0.6,
    evidence=r"The surjection $H^1(\Gamma,H^1(K_\infty,E_1[p^\infty]))\to H^1(\Gamma,\mathrm{Im}\lambda_1)\to0$ is right, because $\mathrm{cd}\,\Gamma=1$ kills $H^2(\Gamma,S(E_1/K_\infty))$. The vanishing of $H^1(\Gamma,H^1)$ from $H^2_{fl}(K_\infty,E_1[p^\infty])=0$ rests entirely on [BV18, Prop 2.2], which I cannot check here. Via Hochschild–Serre, $H^1(\Gamma,H^1(K_\infty))=\ker(H^2_{fl}(K)\to H^2_{fl}(K_\infty)^\Gamma)$, which equals $H^2_{fl}(K,E_1[p^\infty])$ when $H^2_{fl}(K_\infty)=0$. So the cited result must in effect also give $H^2_{fl}(K,E_1[p^\infty])=0$ or an equivalent. That is plausible as cited but not verifiable here (GAP). The hypothesis used ($H^2$) is not the one printed in Thm 5.1; that is reported on C34.",
    passes={"restate": "H^2_fl(K_inf,E1[p^inf])=0 => H^1(Gamma,H^1(K_inf,E1[p^inf]))=0 => H^1(Gamma,Im lambda1)=0",
            "attack": "Consistency with the HS spectral sequence.", "proof_steps": "cited step GAP; surjection OK",
            "hypothesis_ledger": "The H^2 vanishing is not in Thm 5.1 as printed.", "cross_statement": "See C34."},
    prover_hint="unclear", prover_note="Depends on the citation (BV18 Prop 2.2); not formalisable."))
revs.append(R(
    claim_id="C38", outcome="PROOF_DEFECT", error_detected=True, confidence=0.75,
    severity="critical", category="Invalid inference",
    defect_location="proof of Theorem 5.1, l. 630",
    exact_quote="Therefore, \\( \\ker f_4 = \\operatorname{coker} f_4 = 0 \\).",
    evidence=r"The justification reads $\mathrm{Gal}(K_{\infty,w}/K_{\infty,w})\cong\prod_{\ell\ne p}\mathbb Z_\ell$. As written this is false, since that group is trivial. On the charitable reading $\mathrm{Gal}(K^{ur}_{\infty,w}/K_{\infty,w})\cong\prod_{\ell\ne p}\mathbb Z_\ell$, it controls only unramified cohomology. But $J^1_v(E/K_\infty)=\prod_w H^1_{fl}(K_{\infty,w},E[p^\infty])/\mathrm{im}\,\kappa_w=\prod_w H^1(K_{\infty,w},E)[p^\infty]$ (l. 97) is the full local flat cohomology in characteristic $p$, where the $p$-part is wild. The argument uses nothing about $\varphi$, so it would apply to every $p$-power isogeny. Test it on $\varphi=[p]:E\to E$, which has degree $p^2$ with $E_1=E_2=E$ non-isotrivial and so meets the hypotheses. Then $f_4$ is multiplication by $p$ on $\prod_v J^1_v(E/K_\infty)$, and $\ker f_4=\prod_v J^1_v(E/K_\infty)[p]$. That kernel is non-zero as soon as some $J^1_v(E/K_\infty)\neq0$, because a non-zero $p$-primary torsion group has non-zero $p$-torsion. And $J^1_v\neq0$: by local flat duality $H^1(K_w,E)$ is dual to $E(K_w)$, whose formal-group part has infinite $\mathbb Z_p$-rank in characteristic $p$, and restriction along the unramified tower is injective. So the inference '$K_\infty$ unramified $\Rightarrow \ker f_4=\mathrm{coker} f_4=0$' is invalid. Three later steps depend on it: $\ker f_3=0$, $\ker f_5\cong\mathrm{coker} f_3$ (l. 632), and hence $\chi(\Gamma,\ker f_3)=\chi(\Gamma,\mathrm{coker} f_3)=1$. The remaining steps are OK given $f_4$ an isomorphism. $(\mathrm{coker}\lambda_1)^\Gamma=0$ follows from BV18 Rem 2.7(3) plus $H^1(\Gamma,\mathrm{Im}\lambda_1)=0$. $H^1(\Gamma,\mathrm{coker} f_3)=0$ holds as a quotient of $H^1(\Gamma,\mathrm{Im}\lambda_2)$, since $\mathrm{cd}\,\Gamma=1$. Separately, l. 634 says 'the assumption $H^2_{fl}(K_\infty,E_2[p^\infty])$' without '$=0$' (typo).",
    counterexample="phi = [p]: E -> E. Then f_4 is multiplication by p on prod_v J^1_v(E/K_inf), and its kernel J^1[p] is non-zero.",
    passes={"restate": "ker f3=0, (coker f3)^Gamma=0, H^1(Gamma,coker f3)=0 => chi(ker f3)=chi(coker f3)=1",
            "attack": "Apply the phi-independent argument to phi=[p].",
            "proof_steps": "(coker lambda1)^Gamma=0 OK (cited); ker f4=coker f4=0 WRONG; snake on (10) OK given f4 iso; H^1(Gamma,coker f3)=0 OK; chi=1 OK given the above",
            "hypothesis_ledger": "Uses H^2_fl=0 for E1, E2 (not in Thm 5.1 as printed). Unramifiedness is used for a local vanishing it does not justify.",
            "cross_statement": "Garbled Galois group Gal(K_{inf,w}/K_{inf,w})."},
    alternate_readings=["Gal(K^ur_{inf,w}/K_{inf,w}) ≅ prod_{l≠p} Z_l: true, but irrelevant to the wild p-part of local flat H^1."],
    prover_hint="refute",
    prover_note="Witness phi=[p]: f4 is multiplication by p on a non-zero p-primary torsion group.",
    new_claim_suggested="Thm 5.1 proof step (l. 630): K_inf unramified => ker f_4 = coker f_4 = 0"))
revs.append(R(
    claim_id="C39", outcome="PROOF_DEFECT", error_detected=True, confidence=0.82,
    severity="minor", category="Algebraic manipulation",
    defect_location="equation (11), l. 643",
    exact_quote="\\frac{\\chi(\\Gamma, H^2_{\\mathrm{fl}}(K_\\infty, A)) \\times \\chi(\\Gamma, E_1[p^\\infty](K_\\infty)) \\times \\chi(\\Gamma, H^0_{\\mathrm{fl}}(K_\\infty, A))}{\\chi(\\Gamma, H^1_{\\mathrm{fl}}(K_\\infty, A)) \\times \\chi(\\Gamma, E_2[p^\\infty])}",
    evidence=r"Start from $0\to H^0(A)\to E_1[p^\infty](K_\infty)\to E_2[p^\infty](K_\infty)\to H^1(A)\to\ker f_2\to0$ and $\mathrm{coker} f_2\cong H^2(A)$. The isomorphism needs $H^2_{fl}(K_\infty,E_1[p^\infty])=0$, not the $E_2$ version the text cites. The correct ratio is then $\chi(H^2A)\chi(H^0A)\chi(E_2[p^\infty](K_\infty))/(\chi(H^1A)\chi(E_1[p^\infty](K_\infty)))$. Script: `C39: paper - correct = 2*h0E1 - 2*h0E2` (log scale). Concrete orders ($p=3$): $|\ker f_2|$ is 27, the correct formula gives 27, the paper's version implies 243. So $E_1$ and $E_2$ are swapped in (11). The slip is harmless for the final result, because both factors equal 1 by C40. The first equality uses C38's $\chi(\ker f_3)=\chi(\mathrm{coker} f_3)=1$, which is itself unjustified (see C38).",
    checks=["checks/C33_C36_C39_bookkeeping.py"],
    passes={"restate": "chi(c1)/chi(k1)=chi(c2)/chi(k2)=[formula (11)]", "attack": "Symbolic bookkeeping along the long exact sequence.",
            "proof_steps": "first '=' OK given C38; second '=' WRONG (E1/E2 swapped; the wrong H^2 vanishing is quoted)",
            "hypothesis_ledger": "Needs H^2_fl(K_inf,E1[p^inf])=0 for coker f2 ≅ H^2(A).",
            "cross_statement": "Depends on C38."},
    prover_hint="refute",
    prover_note="Log-order bookkeeping: the paper's formula differs from the correct one by 2(e1-e2); witness e1=2, e2=3."))
revs.append(R(
    claim_id="C40", outcome="NO_DEFECT_FOUND", confidence=0.92,
    evidence=r"For finite discrete $M$ and $\Gamma\cong\mathbb Z_p$, $H^0=\ker(\gamma-1)$ and $H^1=\mathrm{coker}(\gamma-1)$, so $\#H^0=\#H^1$ and $\chi=1$. Script: random endomorphisms of $(\mathbb Z/p^k)^n$ for several $(p,k,n)$ all give $\#\ker=\#\mathrm{coker}$. Finiteness of $E_i[p^\infty](K_\infty)$ needs non-isotriviality, which Thm 5.1 assumes (Remark 2.13 omits it). $H^0_{fl}(K_\infty,A)=A(K_\infty)$ is finite since $A$ is finite.",
    checks=["checks/C40_finite_chi.py"],
    passes={"restate": "chi(Gamma,M)=1 for finite M", "attack": "Random finite modules.", "proof_steps": "OK",
            "hypothesis_ledger": "Non-isotriviality used for finiteness.",
            "cross_statement": "This fact undermines C35: a finite ker/coker contributes nothing."},
    prover_hint="prove",
    prover_note="card ker = card coker for an endomorphism of a finite additive group (first isomorphism theorem)."))
for r in revs:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper, r["claim_id"]
json.dump({"reviews": revs}, io.open(os.path.join(audit, 'audit', 'adversary_A3.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", len(revs))
