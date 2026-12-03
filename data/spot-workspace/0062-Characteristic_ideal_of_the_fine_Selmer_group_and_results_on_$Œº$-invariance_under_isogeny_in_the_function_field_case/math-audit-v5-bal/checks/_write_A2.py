import json, io, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper = io.open('../paper.md', encoding='utf-8').read()


def q(s):
    assert s in paper, s
    return s


CEX = ("Any E/L satisfying the hypotheses with rank E(L) >= 1 and S nonempty (a split multiplicative place v). "
       "Concrete family: a semistable rational elliptic surface over F_q(t), p >= 5, with 12 I_1 fibres, after a finite constant "
       "extension L making all fibres split multiplicative and all of NS defined: rank E(L) = 8, Sha(E/L_n) = Br(X_n) = 0 for all n, "
       "so Zhe^S(E/L_n) = 0 and Zhe^S(E/L_inf) = 0. Then e_0 = 8 but corank M^S(E/L) <= 7.")
LOCAL = ("At a split multiplicative v, E(L_v) = L_v^x/q^Z with E_0 = O_v^x = F^x x U^1, U^1 torsion-free and p-adically separated "
         "(char p: (1+x)^{p^k} = 1 + x^{p^k}, so the intersection of the (U^1)^{p^k} is 1). A non-torsion P in E(L) has N P in E_0 with non-trivial "
         "U^1-component, so P has non-zero image in E(L_v)^bullet = (lim_k E(L_v)/p^k) (x) Q_p. Gamma acts trivially at level 0 and Phi_0 = T, so "
         "(Image f_0)[Phi_0] = Image f_0 != 0 whenever rank E(L) >= 1. More generally the Phi_n-idempotent of Q[C_{p^n}] has rational coefficients, so "
         "e_n >= 1 gives a Q-rational element of the Phi_n-part of E(L_n)(x)Q, which maps non-trivially: (Image f_n)[Phi_n] != 0. "
         "Also, u in U^1 of F((pi)) that is a p^k-th power in an unramified extension F'((pi)) is already one in F((pi)) (F perfect), so the image of "
         "the global points in the local terms stays infinite up the tower; hence the localisation image of E(L_inf)(x)Q_p/Z_p at S is infinite, "
         "while Char(M^S^vee) = Char((E(L_inf)(x)Q_p/Z_p)^vee) would force the dual of that image to have trivial char, i.e. to be finite.")

reviews = []
reviews.append(dict(
    claim_id="C31", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85, severity="critical",
    category="Invalid inference",
    defect_location="proof of Proposition 4.6, second paragraph (l. 532)",
    exact_quote=q("Hence, we conclude that \\( (\\operatorname{Image} f_n)[\\Phi_n] = 0 \\)."),
    evidence=("The step infers 'no $\\Phi_n$-torsion' from '$E_0(L_{n,v})^\\bullet$ is isomorphic to countable copies of $\\mathbb{Q}_p$'. "
              "Being a $\\mathbb{Q}_p$-vector space says nothing about the $\\Gamma$-action: $\\mathbb{Q}_p[C_{p^n}]$ has $\\dim V[\\Phi_n]=\\varphi(p^n)>0$ "
              "(checks/C31_phi_torsion.py: `3 1 dim ker Phi_n(gamma) on Q[C_{p^n}] = 2`, `3 2 ... = 6`, `5 1 ... = 4`). "
              "Worse, the conclusion is false. At $n=0$, $\\Phi_0=T$ acts by $0$ on $E(L_v)^\\bullet$, so the claim says $f_0=0$. " + LOCAL),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=CEX,
    checks=["checks/C31_phi_torsion.py"],
    passes=dict(
        restate="For v in S (split multiplicative), the image of the localisation f_n: E(L_n)^bullet -> E(L_{n,v})^bullet (Gamma-equivariant, sum over w|v) has no Phi_n-torsion, for every n >= 0.",
        attack="n = 0: Phi_0 = T kills everything at level 0, so the claim is f_0 = 0, i.e. every global point is locally p-adically trivial at v; false for non-torsion P since U^1 is torsion-free and p-adically separated.",
        proof_steps="E_0 finite index -> E_0^bullet = E^bullet: OK | E_0 = O^x (Tate): OK | E_0^bullet = copies of Q_p: OK (dimension immaterial) | 'Hence (Image f_n)[Phi_n]=0': WRONG (non sequitur, and false)",
        hypothesis_ledger="Split multiplicative at v used only to identify E_0 with units; no stated hypothesis delivers the Gamma-module statement. Only S empty makes it vacuous.",
        cross_statement="Remark 4.7 says Char(M^S) depends on S, yet this step makes s_m = e_m independent of S (the S-fine group would have full corank)."),
    alternate_readings=["f_n into a single w-component: Phi_n-torsion then only makes sense via the decomposition group; at n = 0 the conclusion still reads f_0 = 0, false.",
                        "Reading [Phi_n] as the Phi_m-part for all m <= n: also false (same n = 0 witness)."],
    prover_hint="refute",
    prover_note="Witness at n = 0: any non-torsion global point has non-zero image in U^1 (x) Q_p at a split multiplicative place; Phi_0 = T acts trivially.",
    new_claim_suggested=None))

reviews.append(dict(
    claim_id="C30", outcome="PROOF_DEFECT", error_detected=True, confidence=0.82, severity="critical",
    category="Invalid inference",
    defect_location="proof of Proposition 4.6, last line (l. 554), resting on l. 532",
    exact_quote=q("As \\( (\\operatorname{Image} f_n)[\\Phi_n]=0 \\), we get that \\( e_m = s_m \\)."),
    evidence=("The only link between the $S$-fine multiplicities $s_m$ and the Mordell-Weil multiplicities $e_m$ is the step $(\\mathrm{Image} f_n)[\\Phi_n]=0$ (C31), which is false. "
              "The conclusion itself fails: Prop 4.6 asserts $\\mathrm{Char}(\\mathcal{M}^S(E/L_\\infty)^\\vee)=\\mathrm{Char}((E(L_\\infty)\\otimes\\mathbb{Q}_p/\\mathbb{Z}_p)^\\vee)$ "
              "(by Remark 3.6, $e_n$ is the $\\Lambda/\\Phi_n$ multiplicity of the full Mordell-Weil dual; r = 0 by Remark 4.4), i.e. that the image of the localisation map at $S$ is finite. "
              + LOCAL +
              " Concretely: by Prop 4.2(a),(b) (Zhe^S(E/L_n) finite by Remark 2.8) the multiplicity of $\\Lambda/T$ in $\\mathcal{M}^S(E/L_\\infty)^\\vee$ (shape from Cor 4.1) "
              "equals corank $\\mathcal{M}^S(E/L) \\le \\mathrm{rank}\\,E(L)-1 < e_0$, so $T^{e_0}\\nmid\\mathrm{Char}$. "
              "Secondary: $e_0$ needs rank $E(L_{-1}):=0$, not stated; and '(Image f_n)[Phi_n] = 0' for one n would only give $e_n=s_n$, not $e_m=s_m$ for all m without a compatibility argument."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=CEX,
    checks=["checks/C31_phi_torsion.py"],
    passes=dict(
        restate="L/K finite, L_inf arithmetic Z_p-ext., E good or split mult. everywhere over L, Sha(E/L_n)[p^inf] finite for all n, split mult. at S. Then Char(M^S(E/L_inf)^vee) = (prod_{e_n>=1} Phi_n^{e_n}), e_n = (rk E(L_n) - rk E(L_{n-1}))/phi(p^n).",
        attack="Rank >= 1 over L with S non-empty: localisation of a non-torsion point at a split multiplicative place is non-trivial in E(L_v)^bullet, so V_p M^S(E/L) is a proper subspace and s_0 < e_0.",
        proof_steps="E(L_n)^bullet = sum (Q_p[X]/Phi_m)^{e_m}: OK (Remark 3.6, r=0) | (Image f_n)[Phi_n]=0: WRONG (C31) | 0 -> V_p M^S -> E(L_n)^bullet -> sum E(L_{n,v})^bullet: OK | V_p M^S = sum (Q_p[X]/Phi_m)^{s_m} via Cor 4.3: OK at V_p level | e_m = s_m: WRONG (rests on C31)",
        hypothesis_ledger="Sha finite -> Zhe^S finite -> Cor 4.3 / Prop 4.2(b): used. Split mult at S: used only in C31. Good/split mult everywhere: not visibly used.",
        cross_statement="Contradicts Remark 4.7 (dependence on S). Statement typesets Char(M^S)^vee instead of Char(M^S^vee): typo."),
    alternate_readings=["e_n read as the Lambda/Phi_n multiplicity in (8) (Remark 3.6) or as the rank formula: equal when r = 0; claim fails under both."],
    prover_hint="refute",
    prover_note="Show the Phi_0 = T multiplicity of M^S^vee equals corank M^S(E/L) < rank E(L) = e_0 when a point localises non-trivially at v in S.",
    new_claim_suggested=None))

INH = ("Stated without proof as an 'obvious consequence of Proposition 4.6': with Zhe^S(E/L_inf) finite, 0 -> M^S -> R^S -> Zhe^S -> 0 gives "
       "Char(R^S^vee) = Char(M^S^vee) (multiplicativity; finite modules have trivial char) - that step is OK. But Prop 4.6 is false (C30/C31), and the "
       "counterexample there also satisfies the extra hypothesis: for the rational elliptic surface family Sha(E/L_n) = Br(X_n) = 0 once NS is defined over L, "
       "so Zhe^S(E/L_inf) = lim Zhe^S(E/L_n) = 0. Then e_0 = 8 while the T-multiplicity of Char(R^S^vee) = Char(M^S^vee) is corank M^S(E/L) <= 7. ")
for cid, loc, quote, extra in [
        ("C32", "Theorem 4.9 (l. 564-570)", "The following result is an obvious consequence of Proposition 4.6.",
         " Also: Theorem 4.9 never defines e_n in its statement; at n = 0 the formula needs rank E(L_{-1}) := 0."),
        ("C02", "Theorem 1.1 (l. 21-27)", "Char_Λ(R^S(E/L_∞)^∨) = ( ∏_{e_n≥1, n≥0} Φ_n^{e_n} )",
         " Also: e_0 = (rank E(L_0) - rank E(L_{-1}))/phi(1) uses the undefined rank E(L_{-1}) (read as 0).")]:
    reviews.append(dict(
        claim_id=cid, outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.75, severity="critical",
        category="Counterexample", defect_location=loc, exact_quote=q(quote),
        evidence=INH + LOCAL + extra,
        missing_hypothesis=None, stated_elsewhere=None, counterexample=CEX, checks=["checks/C31_phi_torsion.py"],
        passes=dict(
            restate="Hypotheses of Prop 4.6 plus Zhe^S(E/L_inf) finite => Char_Lambda(R^S(E/L_inf)^vee) = (prod_{e_n>=1} Phi_n^{e_n}).",
            attack="Rank >= 1 over L, S non-empty, Sha = 0 (rational elliptic surface): T-multiplicity on the S-fine side is < e_0.",
            proof_steps="Char(R^S^vee) = Char(M^S^vee) since Zhe^S finite: OK | Char(M^S^vee) = prod Phi_n^{e_n} (Prop 4.6): WRONG",
            hypothesis_ledger="Zhe^S(E/L_inf) finite: used for the reduction to M^S; does not repair the S-dependence.",
            cross_statement="Inherits the defect of C30/C31; Remark 4.7 (char depends on S) is inconsistent with an answer independent of S."),
        alternate_readings=["If S were empty (E good everywhere, e.g. constant curve) the statement is consistent (M^S = MW). With S containing a split multiplicative prime it fails."],
        prover_hint="refute",
        prover_note="Same witness as C30: rational elliptic surface of rank 8 with split multiplicative fibres, Sha = 0; T^8 does not divide Char(R^S^vee).",
        new_claim_suggested=None))

reviews.append(dict(
    claim_id="C03", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.72, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("For a characteristic ideal that is a product of $\\Phi_n$'s, $\\iota(\\Phi_n)=$ unit $\\cdot\\Phi_n$: checks/C03_iota.py gives "
              "$\\Phi_n(1/x)x^{\\varphi(p^n)}/\\Phi_n(x)=1$ for n >= 1 and $-1$ for $\\Phi_0=T$ (indeed $\\iota(T)=-T(1+T)^{-1}$). "
              "The 'i.e. pseudo-isomorphism' is fine here: if $M\\sim\\oplus\\Lambda/f_i^{a_i}$ then $M^\\iota\\sim\\oplus\\Lambda/\\iota(f_i)^{a_i}$, and each $f_i$ is some $\\iota$-stable $\\Phi_n$. "
              "The conclusion survives the failure of Theorem 1.1 (C02): Cor 4.1 (r = 0, Remark 4.4) gives $\\mathcal{M}^S{}^\\vee\\sim\\oplus\\Lambda/\\Phi_{c_i}$, and with Zhe^S finite "
              "$R^S{}^\\vee$ has the same characteristic ideal, a product of $\\Phi$'s, so the functional equation holds even though Thm 1.1's exponents are wrong. "
              "Minor: phrased over K_inf while Thm 1.1 is over L_inf (take L = K). 'Equal char ideals, i.e. pseudo-isomorphic' is invalid for general pairs (Lambda/Phi^2 vs (Lambda/Phi)^2) but valid for M vs M^iota."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C03_iota.py"],
    passes=dict(
        restate="Under Thm 1.1 hypotheses, Char(R^S(E/K_inf)^vee) = Char(R^S(E/K_inf)^{vee,iota}), and R^S^vee ~ R^S^{vee,iota}.",
        attack="Phi_0 = T sign/unit; general char-vs-pseudo-iso gap; neither breaks it for M vs M^iota.",
        proof_steps="No proof given; route via Thm 1.1 rests on a false result (C02) but the route via Cor 4.1 + Zhe^S finite works: GAP (fillable)",
        hypothesis_ledger="Zhe^S finite: needed (Remark 1.3). Arithmetic extension: needed for r = 0.",
        cross_statement="Depends on C02 whose exponents are wrong; the conclusion does not depend on the exponents."),
    alternate_readings=[], prover_hint="prove",
    prover_note="Use the Cor 4.1 shape plus iota(Phi_n) = unit * Phi_n (palindromic cyclotomic polynomial); avoid Thm 1.1.",
    new_claim_suggested=None))

reviews.append(dict(
    claim_id="C23", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("With r = 0, (8) embeds $X=(A(L_\\infty)\\otimes\\mathbb{Q}_p/\\mathbb{Z}_p)^\\vee$ into $\\oplus\\Lambda/\\Phi_{c_i}$, so $X$ is killed by $f=\\prod_c\\Phi_c$ (distinct c) "
              "and is a finitely generated $\\mathbb{Z}_p$-module. $\\mathcal{M}^S\\subset A(L_\\infty)\\otimes\\mathbb{Q}_p/\\mathbb{Z}_p$, so by Pontryagin duality $\\mathcal{M}^S{}^\\vee$ is a quotient of $X$, "
              "still killed by the squarefree $f$ and $\\mathbb{Z}_p$-finitely generated (mu = 0). If $\\mathcal{M}^S{}^\\vee\\sim\\oplus\\Lambda/g_j^{a_j}$ then $g_j^{a_j}\\mid f\\,p^k$ ($p^k$ kills the finite cokernel), "
              "so $a_j=1$ and $g_j\\in\\{\\Phi_c\\}$. The c_i are fresh ('for some u, c_i'), consistent with Cor 4.3's 'as in Corollary 4.1'."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
    passes=dict(
        restate="If r = 0 in (8) then M^S(A/L_inf)^vee ~ sum_{i=1}^u Lambda/Phi_{c_i} for some u, c_i.",
        attack="Could a quotient contain Lambda/Phi^2 or Lambda/p^a? No: annihilated by squarefree f and Z_p-finitely generated.",
        proof_steps="dual of sub = quotient of dual: OK | quotient killed by f: OK | structure theorem: OK (unwritten)",
        hypothesis_ledger="r = 0 used (finite generation over Z_p).",
        cross_statement="Prop 3.5 (8) uses c_i for MW; Cor 4.1 reuses the symbols with a different meaning - notational only."),
    alternate_readings=[], prover_hint="prove",
    prover_note="Module over Lambda/(f), f squarefree product of distinct Phi_c; structure theorem.", new_claim_suggested=None))

reviews.append(dict(
    claim_id="C26", outcome="PROOF_DEFECT", error_detected=True, confidence=0.62, severity="minor",
    category="Invalid inference",
    defect_location="Corollary 4.3 statement and proof (l. 496-502)",
    exact_quote=q("Then there is a $\\Lambda$-isomorphism"),
    evidence=("The proof only shows $\\mathcal{M}^S(E/L_n)^\\vee$ equals $\\oplus_{c_i\\le n}\\Lambda/\\Phi_{c_i}$ 'up to finite modules', then cites [Lei23, Remark 2.4] for an honest $\\Lambda$-isomorphism on $T_p$. "
              "Up-to-finite does not give an isomorphism of lattices when distinct $c_i$ occur: $\\mathbb{Z}_p[C_p]=\\Lambda/\\omega_1$ is a lattice in $\\mathbb{Q}_p\\oplus\\mathbb{Q}_p(\\zeta_p)$, pseudo-isomorphic to "
              "$\\Lambda/\\Phi_0\\oplus\\Lambda/\\Phi_1$ but not isomorphic: coinvariants differ. checks/C26_lattice.py (p = 3): `Z[C_p]: SNF(gamma-1) = [1, 1, 0]` (coinvariants Z) vs "
              "`Z+Z[zeta_p]: SNF(gamma-1) = [1, 3, 0]` (coinvariants Z + Z/3). So if $\\mathcal{M}^S(E/L_1)$ contains a Galois-free orbit lattice of points, "
              "$T_p\\mathcal{M}^S(E/L_1)\\cong\\mathbb{Z}_p[C_p]\\not\\cong\\Lambda/\\Phi_0\\oplus\\Lambda/\\Phi_1$. The isomorphism holds after $\\otimes\\mathbb{Q}_p$ ($V_p$), which is all Prop 4.6 uses. "
              "Not exhibited on an actual elliptic curve and Lei23 Remark 2.4 is not available here, hence confidence below 0.7."),
    missing_hypothesis=None, stated_elsewhere=None,
    counterexample="Lattice level: Z_p[C_p] vs Z_p + Z_p[zeta_p] (p = 3); arithmetic realisation not exhibited.",
    checks=["checks/C26_lattice.py"],
    passes=dict(
        restate="r = 0, Zhe^S(E/L_n) finite for all n => T_p M^S(E/L_n) isomorphic to sum_{c_i<=n} Lambda/Phi_{c_i} as Lambda-modules.",
        attack="Distinct c_i: lattices in a sum of cyclotomic fields need not split.",
        proof_steps="(Lambda/Phi_c)_{Gamma_n} finite for c > n: OK (Res(Phi_c, omega_n) a non-zero p-power) | M^S(E/L_n)^vee ~ sum_{c_i<=n} up to finite via Prop 4.2: OK | up-to-finite => isomorphism on T_p [Lei23 Rem 2.4]: GAP/WRONG in general",
        hypothesis_ledger="Zhe^S(E/L_n) finite: used for coker(m_n) finite (Prop 4.2(b)). r = 0: used.",
        cross_statement="Prop 4.6 uses it only as V_p (Q_p-isomorphism), where it is fine."),
    alternate_readings=["If 'Lambda-isomorphism' is read after tensoring with Q_p (V_p), the claim is correct."],
    prover_hint="unclear",
    prover_note="True for V_p; the T_p version fails at lattice level (Z_p[C_p]); arithmetic witness not built.",
    new_claim_suggested=None))

reviews.append(dict(
    claim_id="C29", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.65, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("Cor 4.3 needs r = 0 and Zhe^S(E/L_n) finite. r = 0 holds for the arithmetic Z_p-extension (Remark 4.4, OT09); Zhe^S finite follows from Sha(E/L_n)[p^inf] finite (Remark 2.8). "
              "E_q: y^2 = x^3 + t^q - t is smooth for p > 3 (discriminant a multiple of (t^q-t)^2), isotrivial (j = 0), with additive reduction at the roots of t^q - t; Cor 4.3 needs no reduction hypothesis. "
              "Sha finiteness over L_n: plausible from GU20 (BSD for these twisted constant curves over constant extensions) but GU20 Thm 8.2 is not checkable here. "
              "Presentation gaps: L and L_n are undefined in the example (must mean L = K, arithmetic tower). E_q does not satisfy Prop 4.6's semistability hypotheses, so it does not illustrate Thm 1.1."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
    passes=dict(
        restate="For p > 3, K = F_p(t), E_q: y^2 = x^3 + t^q - t, L = K, L_inf arithmetic: Sha(E_q/L_n)[p^inf] finite for all n, hence Cor 4.3 applies.",
        attack="Checked smoothness, reduction type, and which hypotheses Cor 4.3 actually needs.",
        proof_steps="GU20 => Sha finite: cited (unverifiable) | Remark 2.8 => Zhe^S finite: OK | Remark 4.4 => r = 0: OK",
        hypothesis_ledger="p > 3 ensures a smooth Weierstrass model; arithmetic extension implicit.",
        cross_statement="Depends on C26 whose T_p-isomorphism is overstated."),
    alternate_readings=["If L_inf were the geometric Z_p-extension, Remark 4.4 would not give r = 0; the arithmetic reading is the only consistent one."],
    prover_hint="unclear", prover_note="Rests on a cited Sha-finiteness result; no formal route.", new_claim_suggested=None))

order = ["C02", "C03", "C23", "C26", "C29", "C30", "C31", "C32"]
reviews.sort(key=lambda r: order.index(r["claim_id"]))
json.dump({"reviews": reviews}, io.open('audit/adversary_A2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("wrote", len(reviews))
