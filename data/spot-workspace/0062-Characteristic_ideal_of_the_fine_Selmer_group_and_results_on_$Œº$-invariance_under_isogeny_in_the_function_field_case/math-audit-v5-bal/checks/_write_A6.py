import json, sys
paper = open(sys.argv[1], encoding='utf-8').read()
Q21 = r"0 = (A(L_n) \otimes \mathbb{Q}_p/\mathbb{Z}_p)_{\mathrm{div}} \longrightarrow ((A(L_\infty) \otimes \mathbb{Q}_p/\mathbb{Z}_p)^{\Gamma_n})_{\mathrm{div}} \longrightarrow (C_n)_{\mathrm{div}} \longrightarrow 0."
Q46 = "coker(g₂) = H¹(G_S(K), A) and ker(g₂) = H¹(G_S(K), A) / (E₂[ℓ^∞](K_cyc) / (E₁[ℓ^∞](K_cyc) / H⁰(G_S(K), A)))."
Q47 = r"\text{coker}(g_2) = H^1(G_S(K), A)\ \text{and}\ \ker(g_2) = H^0(G_S(K), A)."
for q in (Q21, Q46, Q47):
    assert q in paper, q
toy = open('checks/toy_out.txt', encoding='utf-8-sig').read()
R = []


def rev(**k):
    base = dict(outcome=None, error_detected=False, confidence=0.0, severity=None, category=None,
                defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, checks=[], passes={}, alternate_readings=[],
                prover_hint="unclear", prover_note="", new_claim_suggested=None)
    base.update(k)
    R.append(base)


rev(claim_id="C20", outcome="NO_DEFECT_FOUND", confidence=0.75,
    evidence=("Every step checks. $A(L_\\infty)[p]\\subset A[p](L^{sep})$, which has order $\\le p^{g}$ for any abelian variety in characteristic $p$, so it is finite with no non-isotriviality needed (this addresses the lead). "
              "$A(L_n)[p^\\infty]$ is finite: for global $L_n$ by Lang-Néron (finite constant field); for local $L_n$ because the formal group has no $p$-torsion in characteristic $p$ ($[p]$ is purely inseparable) and the component group and $\\tilde A_{ns}(\\mathbb F_v)$ are finite. "
              "$X/pX$ finite gives f.g. torsion with $\\mu=0$; $X/\\omega_nX=(A(L_n)[p^\\infty])^\\vee$ finite gives char coprime to $\\omega_n$. "
              "(ii): $D=A(L_\\infty)[p^\\infty]\\cong(\\mathbb Q_p/\\mathbb Z_p)^\\lambda\\oplus F$, so $D/p^nD$ is a quotient of $F$; and $(D/\\omega_nD)^\\vee=X[\\omega_n]$ is finite (char coprime to $\\omega_n$), hence inside the maximal finite submodule of $X$, so bounded. "
              "(iii): $\\ker S_n\\subset H^1(\\Gamma_n,D)=D/\\omega_nD$ for procyclic $\\Gamma_n$, and $\\ker MW_n\\subset\\ker S_n$ via the Kummer injection. Only cosmetic issues: the typo $A(F_\\infty)$, and $S(A/L)$ is undefined when $L$ is local."),
    passes={"restate": "For an abelian variety A over a finite extension L of K or K_v and a Z_p-extension L_inf: X=(A(L_inf)[p^inf])^dual is f.g. torsion with mu=0 and char coprime to every omega_n; D/p^n and D/omega_n are bounded; ker MW_n and ker S_n are bounded.",
            "attack": "Constant ordinary E over the arithmetic extension: D is isomorphic to Q_p/Z_p, X=Z_p, char = T-(u-1) with u a non-root-of-unity unit, coprime to omega_n. The claim survives.",
            "proof_steps": "X/pX iso: OK; finiteness of A(L_inf)[p]: OK (order <= p^g); X/omega_n: OK; (ii) from structure: OK; ker S_n in H^1(Gamma_n,D): OK; ker MW_n in ker S_n: OK",
            "hypothesis_ledger": "No non-isotriviality is needed; S_n for local L is undefined (presentation only).",
            "cross_statement": "Consistent with Remark 2.13 and Prop 4.2 usage."},
    prover_hint="prove", prover_note="Nakayama on X/pX; X[omega_n] lies in the maximal finite submodule; H^1 of procyclic = coinvariants.")

rev(claim_id="C21", outcome="PROOF_DEFECT", error_detected=True, confidence=0.75, severity="minor",
    category="Invalid inference",
    defect_location="proof of Prop 3.5, display after 'we obtain the following short exact sequence' and the direct-limit display that follows (ll. 395-402)",
    exact_quote=Q21,
    evidence=("$A(L_n)\\otimes\\mathbb Q_p/\\mathbb Z_p\\cong(\\mathbb Q_p/\\mathbb Z_p)^{\\mathrm{rk}A(L_n)}$ is divisible, so its maximal divisible subgroup is the whole group, not $0$. The asserted '$0=(A(L_n)\\otimes\\mathbb Q_p/\\mathbb Z_p)_{\\rm div}$' is false whenever $\\mathrm{rk}\\,A(L_n)>0$. "
              "The next conclusion $\\varinjlim_n((A(L_\\infty)\\otimes\\mathbb Q_p/\\mathbb Z_p)^{\\Gamma_n})_{\\rm div}=0$ is also false. Writing $M=A(L_\\infty)\\otimes\\mathbb Q_p/\\mathbb Z_p$, the image of $A(L_n)\\otimes\\mathbb Q_p/\\mathbb Z_p$ is divisible and so lies in $(M^{\\Gamma_n})_{\\rm div}$, and these images exhaust $M$. So the limit is $M\\neq0$. "
              "The duality step is also misaligned: the dual of $(X/\\omega_nX)[p^\\infty]$ is $M^{\\Gamma_n}/(M^{\\Gamma_n})_{\\rm div}$, not $(M^{\\Gamma_n})_{\\rm div}$. "
              "The statement itself is TRUE by a corrected argument: $M^{\\Gamma_n}/(M^{\\Gamma_n})_{\\rm div}$ is a quotient of $C_n$, because the image of $MW_n$ is divisible. $\\varinjlim C_n=0$ then gives $\\varinjlim M^{\\Gamma_n}/{\\rm div}=0$, whose dual is $\\mathcal G(X)=0$. "
              "Also, the cited 'Lemma 2.9(iii)' is never stated in the paper: l. 205 says 'Let us recall the following lemma from [Lee20]:' and no lemma follows. Part (2) follows correctly from (1): $\\mathcal G=0$ excludes $\\Lambda/p^m$, $\\Lambda/g^e$ with $g$ coprime to every $\\omega_n$, and $\\Phi_m^e$ with $e\\ge2$; injectivity holds because $X$ is $\\mathbb Z_p$-torsion-free."),
    passes={"restate": "M=A(L_inf) tensor Qp/Zp; G(M^dual)=0 and M^dual embeds into Lambda^r + sum Lambda/Phi_{c_i} with finite cokernel.",
            "attack": "The statement survives (corrected proof above).",
            "proof_steps": "lim C_n=0: OK; '0=(A(L_n) tensor Qp/Zp)_div' sequence: WRONG; lim (M^{Gamma_n})_div=0: WRONG (it equals M); dual = G: WRONG object (needs the quotient by div); classification via G-properties: OK; injectivity: OK",
            "hypothesis_ledger": "Lemma 2.9 used but never stated.",
            "cross_statement": "The recalled G-property 'G(Lambda/omega_{e+1,e})' garbles property (3) of section 2.4 (G(Lambda/Phi_m^e)=Lambda/Phi_m^{e-1})."},
    prover_hint="prove", prover_note="Use M^{Gamma_n}/div as a quotient of C_n and lim C_n = 0; then structure theorem with the G-properties.",
    new_claim_suggested="Lemma 2.9 (from Lee20) is cited in the proof of Prop 3.5 and before Remark 2.11 but never stated; add it as a claim.")

rev(claim_id="C24", outcome="NO_DEFECT_FOUND", confidence=0.72,
    evidence=("Part (a) follows. $\\mathcal M^S(E/L_n)\\hookrightarrow R^S(E/L_n)$ and the diagram commutes, so $\\ker m_n\\subset\\ker f_n\\subset\\ker g_n=H^1(\\Gamma_n,E(L_\\infty)[p^\\infty])$. That group is bounded by Lemma 3.4(ii), since it is the coinvariants $D/\\omega_nD$. "
              "The finiteness of $\\ker h_n$, including the Remark 2.11 split-multiplicative point raised in the leads, is used only for $\\mathrm{coker} f_n$, i.e. part (b), and not for (a). In any case $E(L_{n,v})[p^\\infty]$ is finite for any local field of characteristic $p$. "
              "Presentation defects that do not affect (a): the vertical arrows are drawn from $L_\\infty$ to $L_n$ (reversed); $\\lambda_{L_n}$ is undefined; part (b) is invoked ('To prove (a) and (b)') but never stated. Remark 2.13 cites [BL09a, Lemma 4.3] for finiteness of $E[p^\\infty](K_d)$, which may need non-isotriviality. The bound needed here comes from Lemma 3.4(ii) regardless."),
    passes={"restate": "For E over a finite extension L of K: ker(M^S(E/L_n) -> M^S(E/L_inf)^{Gamma_n}) is finite with bounded order.",
            "attack": "Constant E over the arithmetic extension: D is isomorphic to Q_p/Z_p and the coinvariants are 0. Bounded.",
            "proof_steps": "ker m_n in ker f_n: OK; ker f_n in ker g_n: OK; ker g_n = H^1(Gamma_n,D): OK; bounded: OK via Lemma 3.4(ii) (paper cites Remark 2.13); ker h_n finite: only for (b)",
            "hypothesis_ledger": "No extra hypothesis is needed for (a).",
            "cross_statement": "Part (b) is referenced but never stated (statement ends at (a))."},
    prover_hint="prove", prover_note="ker m_n embeds in H^1(Gamma_n, E(L_inf)[p^inf]) = coinvariants; bounded by Lemma 3.4(ii).",
    new_claim_suggested="Prop 4.2(b) (coker m_n finite when the fine Sha of E/L_n is finite) is used in Cor 4.3 but never stated.")

rev(claim_id="C28", outcome="NO_DEFECT_FOUND", confidence=0.78,
    evidence=("$E(L_\\infty)\\otimes\\mathbb Q_p/\\mathbb Z_p\\hookrightarrow S(E/L_\\infty)$, so its dual is a quotient of $S(E/L_\\infty)^\\vee$. If the latter is $\\Lambda$-torsion, so is the former, hence $r=0$. Only the injection is needed, not full corank additivity. "
              "I could not check from the manuscript whether [OT09, Thm 1.7] requires extra hypotheses (e.g. semistable reduction); the formaliser should take this as a citation."),
    passes={"restate": "For the arithmetic Z_p-extension: S(E/L_inf)^dual is torsion, hence the Lambda-rank r in (8) for A=E is 0.",
            "attack": "No counterexample: a quotient of a torsion module is torsion.",
            "proof_steps": "torsion of S^dual: cited; quotient torsion: OK; r = rank: OK",
            "hypothesis_ledger": "The hypotheses of OT09 Thm 1.7 cannot be checked here.",
            "cross_statement": "Consistent with Cor 4.1/4.3, which assume r = 0."},
    prover_hint="prove", prover_note="A quotient of a torsion Lambda-module is torsion; the rank of the dual of a submodule is at most the corank of the ambient module.")

rev(claim_id="C46", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="minor",
    category="Cross-statement inconsistency", defect_location="Appendix A, proof of Thm A.1, Case 1 (l. 748)",
    exact_quote=Q46,
    evidence=("Long exact sequence over $G_S(K_{cyc})$ for $0\\to A\\to E_1[\\ell^\\infty]\\xrightarrow{\\varphi}E_2[\\ell^\\infty]\\to0$: "
              "$\\dots\\to E_2(K_{cyc})\\xrightarrow{\\delta}H^1(A)\\to H^1(E_1)\\xrightarrow{g_2}H^1(E_2)\\to H^2(A)\\to H^2(E_1)$. "
              "Hence $\\mathrm{coker}(g_2)=\\ker(H^2(G_S(K_{cyc}),A)\\to H^2(G_S(K_{cyc}),E_1[\\ell^\\infty]))$, a subgroup of $H^2$ and NOT $H^1(G_S(K),A)$. Moreover the needed vanishing is that of $H^2(E_1)$, while the paper invokes $H^2(E_2)$. "
              "The kernel formula has the right shape but the wrong base: it should use $H^1(G_S(K_{cyc}),A)$ and $H^0(G_S(K_{cyc}),A)$, not $G_S(K)$. "
              "The paper contradicts itself: the Euler-characteristic display a few lines later puts $\\chi(\\Gamma,H^2(G_S(K_\\infty),A))$ in the numerator for $\\mathrm{coker}(g_2)$, i.e. it uses $\\mathrm{coker}\\,g_2=H^2$. "
              "The finiteness inference 'E_i[l^inf](K_cyc) finite, hence ker(g2), coker(g2) finite' does not follow either. It needs finiteness of $H^1$ and $H^2$ of $G_S(K_{cyc})$ with coefficients in $A$, which is never argued. "
              "Toy check (free group acting trivially, $B=\\mathbb Z/\\ell^2\\to C=\\mathbb Z/\\ell$, $A=\\mathbb Z/\\ell$): $\\mathrm{coker}\\,g_2$ is trivial while $H^1(A)\\ne0$.\n```\n" + toy + "```"),
    counterexample="Toy model with G free on k generators acting trivially: |coker g2| = 1 but |H^1(A)| = l^k.",
    checks=["checks/C47_les_degrees.py"],
    passes={"restate": "Case 1 claims coker(g2)=H^1(G_S(K),A), ker(g2)=H^1(G_S(K),A)/(E2(K_cyc)/(E1(K_cyc)/A(K))), and both are finite.",
            "attack": "The degree bookkeeping of the long exact sequence puts coker g2 in H^2.",
            "proof_steps": "ker formula: GAP (wrong base field); coker formula: WRONG (degree 1 instead of 2); 'hence finite': GAP",
            "hypothesis_ledger": "Uses H^2(K_cyc,E_2)=0, but H^2(K_cyc,E_1)=0 is what is needed.",
            "cross_statement": "Contradicts the subsequent Euler-characteristic display, which uses H^2(A) for coker g2."},
    prover_hint="refute", prover_note="The long exact sequence gives coker g2 inside H^2(G_S(K_cyc),A); a toy free-group model witnesses coker g2 != H^1(A).")

rev(claim_id="C47", outcome="PROOF_DEFECT", error_detected=True, confidence=0.82, severity="critical",
    category="Invalid inference", defect_location="Appendix A, proof of Thm A.1, Case 2 (l. 772)",
    exact_quote=Q47,
    evidence=("Over the trivialising extension $K_\\infty$, $G_S(K_\\infty)$ acts trivially on $A$, $E_1[\\ell^\\infty]$ and $E_2[\\ell^\\infty]$. Also $K(E_1[\\ell^\\infty])=K(E_2[\\ell^\\infty])$ since $V_\\ell E_1\\cong V_\\ell E_2$. "
              "So $E_1[\\ell^\\infty](K_\\infty)\\to E_2[\\ell^\\infty](K_\\infty)$ is surjective, $\\delta=0$, and the long exact sequence gives "
              "$\\ker g_2\\cong H^1(G_S(K_\\infty),A)=\\mathrm{Hom}_{cts}(G_S(K_\\infty),A)$ and $\\mathrm{coker}\\,g_2=\\ker(H^2(G_S(K_\\infty),A)\\to H^2(E_1))$. "
              "The paper's $\\ker(g_2)=H^0(G_S(K),A)=A(K)$ and $\\mathrm{coker}(g_2)=H^1(G_S(K),A)$ shift both degrees down by one and use the wrong base field. "
              "It also contradicts Case 1 (C46), where by the same 'similar' argument $\\ker g_2$ was a quotient of $H^1(A)$. "
              "This is load-bearing. Case 2 needs $\\ker g_2$ and $\\mathrm{coker}\\,g_2$ finite for $\\chi(G_\\infty,\\cdot)$ to be defined. $H^0(G_S(K),A)$ and $H^1(G_S(K),A)$ are finite, but the true groups $H^1, H^2(G_S(K_\\infty),A)$ are cohomology over an infinite $\\ell$-adic Lie extension and need not be finite. The paper gives no argument. "
              "Toy check with trivial action and a free group on $k$ generators: $|\\ker g_2|=\\ell^k$ while $|H^0(A)|=\\ell$. Equality fails for every $k\\ge2$.\n```\n" + toy + "```"),
    counterexample="Trivial-action model (as in the trivialising extension), G free on 2 generators, B=Z/l^2, A=lB: |ker g2| = l^2 != |H^0(A)| = l; |coker g2| = 1 != |H^1(A)| = l^2.",
    checks=["checks/C47_les_degrees.py"],
    passes={"restate": "Case 2 (K_inf = K(E[l^inf])): coker(g2)=H^1(G_S(K),A), ker(g2)=H^0(G_S(K),A).",
            "attack": "The long exact sequence with trivial action gives ker g2 = H^1(G_S(K_inf),A) and coker g2 inside H^2.",
            "proof_steps": "LES: OK; identification of ker: WRONG; identification of coker: WRONG; implied finiteness: GAP",
            "hypothesis_ledger": "Finiteness of H^1 and H^2(G_S(K_inf),A) is needed and not established; H^2(K_inf,E_1)=0 is needed rather than E_2.",
            "cross_statement": "Inconsistent with Case 1's ker(g2) formula (C46), although the paper says 'Similar to Case 1'."},
    prover_hint="refute", prover_note="With trivial action, ker g2 = Hom(G_S(K_inf),A), not A(K); a free-group toy model with 2 generators is a witness.")

rev(claim_id="C48", outcome="NO_DEFECT_FOUND", confidence=0.85,
    evidence=("Tate's global Euler-characteristic formula: for a global function field and a finite module of order prime to $p$, $\\chi(G_S(K),A)=1$ because there are no archimedean places. It is also clear from Hochschild-Serre over $\\bar{\\mathbb F}K$ with $\\hat{\\mathbb Z}$ acting, since $\\chi(\\hat{\\mathbb Z},\\text{finite})=1$. "
              "The preceding reduction (HS for $\\Gamma\\cong\\mathbb Z_\\ell$, cd 1) is correct once $\\mathrm{coker}\\,g_2=H^2$ is used; see C46. Its '$f_2$' is a typo for $g_2$. "
              "Check that $\\chi(\\mathbb Z_\\ell,M)=1$ for finite $M$: 200 random finite modules with a random automorphism, ker(gamma-1) and coker(gamma-1) always of equal order (`trials=200, ker!=coker count: 0`)."),
    checks=["checks/C48_chi_procyclic.py"],
    passes={"restate": "chi(Gal(K_S/K),A)=1 for finite l-primary A, l != p.",
            "attack": "No archimedean places, so the formula gives 1; S empty also gives 1.",
            "proof_steps": "citation of Tate/Milne: OK",
            "hypothesis_ledger": "l != p, A finite: stated.",
            "cross_statement": "Depends on C46 bookkeeping only via the ratio."},
    prover_hint="prove", prover_note="Tate global Euler characteristic formula with no archimedean places.")

rev(claim_id="C49", outcome="NO_DEFECT_FOUND", confidence=0.85,
    evidence=("Local Euler characteristic formula: $\\chi(K_v,A)=\\|\\#A\\|_v$, which is $1$ when $\\#A$ is prime to the residue characteristic $p$; here $A$ is $\\ell$-primary with $\\ell\\neq p$. "
              "It can also be seen directly: the $\\ell$-part of $G_{K_v}$ is tame, $\\mathbb Z_\\ell(1)\\rtimes\\hat{\\mathbb Z}$, and the Euler characteristic of a finite module over it is 1. "
              "Whether the second sentence (ratio for $g_2$ equal to 1 'by calculations similar to Case 1') holds depends on the corrected identification of $\\ker g_2$ and $\\mathrm{coker}\\,g_2$; see C47."),
    checks=["checks/C48_chi_procyclic.py"],
    passes={"restate": "chi(Gal(K_v^sep/K_v),A)=1 for finite A of order prime to p.",
            "attack": "No failing instance.",
            "proof_steps": "citation: OK",
            "hypothesis_ledger": "l != p is a standing assumption of Part II.",
            "cross_statement": "The accompanying claim about the g_2 ratio inherits C47's defect."},
    prover_hint="prove", prover_note="Tate local Euler characteristic: chi = ||#A||_v = 1 for l != p.")

json.dump({"reviews": R}, open('audit/adversary_A6.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("ok", len(R))

