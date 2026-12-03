import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf8').read()


def R(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, alternate_readings=[],
                new_claim_suggested=None)
    base.update(k)
    return base


cyc = "checks/C01_C04_C11_C27_cyclotomic.py"
rev = [
R(claim_id="C01", confidence=0.97, checks=[cyc],
  evidence="Sympy: for p in {2,3,5,7}, n=1..3, $((1+T)^{p^n}-1)/((1+T)^{p^{n-1}}-1)$ divides exactly and equals $\\Phi_{p^n}(1+T)$ (`C01 True` in every case). Standard: $x^{p^n}-1=\\prod_{d\\mid p^n}\\Phi_d(x)$, and dividing by $x^{p^{n-1}}-1=\\prod_{d\\mid p^{n-1}}\\Phi_d$ leaves $\\Phi_{p^n}$.",
  passes={"restate": "For prime p and n>=1: omega_n/omega_{n-1} = Phi_{p^n}(1+T) in Z[T], hence in Lambda.",
          "attack": "n=1 (p=2: T+2; p=3: T^2+3T+3), index shift checked; no failure.",
          "proof_steps": "No proof given; the standard factorisation is OK.",
          "hypothesis_ledger": "n>=1 is needed (n=0 would need omega_{-1}) and is stated. p prime is used.",
          "cross_statement": "l.198 redefines Phi_n = omega_n/omega_{n-1} (n>=1) and Phi_0 = 'X' (meaning T; l.190 writes omega_{0,-1} := T). This is consistent with l.19 for n>=1, and Phi_0 = T = Phi_1(1+T)."},
  prover_hint="prove", prover_note="(X+1)^{p^n}-1 = (cyclotomic (p^n)).comp(X+1) * ((X+1)^{p^{n-1}}-1): use cyclotomic_prime_pow_mul_X_pow_sub_one and compose with X+1."),
R(claim_id="C04", confidence=0.93, checks=[cyc],
  evidence="Sympy: $x^{\\varphi(p^n)}\\Phi_{p^n}(1/x)=\\Phi_{p^n}(x)$ for p in {2,3,5,7}, n=1..3. Hence $\\iota(\\Phi_n)=\\Phi_{p^n}((1+T)^{-1})=(1+T)^{-\\varphi(p^n)}\\Phi_n$, a unit multiple because $1+T\\in\\Lambda^\\times$. For $\\Phi_0=T$: $\\iota(T)=(1+T)^{-1}-1=-T(1+T)^{-1}$, also a unit multiple. So $\\iota$ fixes every ideal $(\\Phi_n)$.",
  passes={"restate": "For n>=0, iota(Phi_n) = u_n Phi_n with u_n in Lambda^x.",
          "attack": "Boundary Phi_0 = T (x-1 is antipalindromic) has unit -(1+T)^{-1}; p=2 checked; no failure.",
          "proof_steps": "Not written in the paper; palindromicity of Phi_m for m>1 is standard. OK.",
          "hypothesis_ledger": "Uses only that 1+T is a unit in Z_p[[T]].",
          "cross_statement": "Separate from this claim (route to C03): Cor. 1.2 (l.35) says equality of characteristic ideals means 'i.e. there is a pseudo-isomorphism'. Equal characteristic ideals do not give a pseudo-isomorphism in general (Lambda/Phi^2 vs (Lambda/Phi)^2). A pseudo-isomorphism follows only if the elementary module itself is known and iota-stable."},
  prover_hint="prove", prover_note="Polynomial.cyclotomic is palindromic for n>1 (reverse = self); state the unit-multiple claim via reflect or in Laurent polynomials."),
R(claim_id="C11", confidence=0.92, checks=[cyc],
  evidence="$\\omega_n$ is monic of degree $p^n$ (checked). By Weierstrass division $\\Lambda/\\omega_n\\cong\\mathbb Z_p[T]/(\\omega_n)\\cong\\mathbb Z_p^{p^n}$, which has no p-torsion. So $(\\Lambda/\\omega_n)[p^\\infty]=0$ for all n and $\\mathfrak G(\\Lambda)=0$. The 'Hence torsion' part rests on [Lee20, Lemma A.2.9]: X is pseudo-isomorphic to Lambda^r plus a torsion module, and $\\mathfrak G$ is additive and preserves pseudo-isomorphism (property (4)).",
  passes={"restate": "For each n, Z_p[[T]]/omega_n has no nonzero p-power torsion. So the inverse limit G(Lambda) is 0, and G(X) is Lambda-torsion for finitely generated X.",
          "attack": "n=0: Lambda/T = Z_p is torsion-free. No failure.",
          "proof_steps": "Cited from [Lee20]. The first part is OK. The 'Hence' step is a GAP, filled by (4), additivity and the structure theorem.",
          "hypothesis_ledger": "The 'hence' part needs X finitely generated (stated at l.192).",
          "cross_statement": "Notation clash at l.198: 'Phi_0 = X' uses X for the variable while X also names the module. Harmless (it means T)."},
  alternate_readings=["Phi_0 = X read as the variable T (intended) or as the module X (meaningless); only the first reading makes sense."],
  prover_hint="prove", prover_note="Z_p[X]/(monic f) is free over Z_p (AdjoinRoot.powerBasis'), so it has no p-torsion."),
R(claim_id="C14", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.95, severity="critical", category="Counterexample",
  defect_location="Lemma 2.12, displayed inequalities (l. 235)",
  exact_quote="|H^1(G, B)| \\leq |B|^d \\text{ and } |H^1(G, B)| \\leq |B|^{\\frac{d(d-1)}{2}}",
  evidence="The second inequality is false. For $d=1$ it reads $|H^1(\\mathbb Z_p,B)|\\le |B|^0=1$, i.e. $H^1=0$ for every finite p-primary B. But for procyclic $G$, $H^1(G,B)=B/(\\gamma-1)B$, which is nonzero for every nonzero finite p-primary B (a pro-p group acting on a finite p-group has nonzero coinvariants). Concretely, for $B=\\mathbb Z/p$ with trivial action, $H^1=\\mathrm{Hom}_{cont}(\\mathbb Z_p,\\mathbb Z/p)\\cong\\mathbb Z/p$. For $d=2$ and trivial action on $B=\\mathbb Z/p$: $|H^1|=p^2>|B|^1=p$. Script output:\n```\np=3 d=1 B=Z/3 trivial: |H^1|=3  |B|^d=3 ok=True  |B|^(d(d-1)/2)=1 ok=False\np=3 d=2 B=Z/3 trivial: |H^1|=9  |B|^d=9 ok=True  |B|^(d(d-1)/2)=3 ok=False\np=5 d=1 B=Z/25 gamma=x6: |H^1|=|B/(u-1)B|=5 > |B|^0=1 : True\n```\nThe first bound $|H^1|\\le|B|^d$ is correct (a continuous cocycle is determined by its values on d topological generators). The source statement is almost certainly $|H^2(G,B)|\\le|B|^{d(d-1)/2}$; in general $|H^i|\\le|B|^{\\binom d i}$ (Koszul complex), so the paper has misprinted $H^2$ as $H^1$. The later uses (Remark 2.13, l. 472) need only the first bound, so the damage stays in this lemma, but the lemma as printed is false.",
  counterexample="d=1, G=Z_p, B=Z/p with trivial action: |H^1(G,B)| = p > 1 = |B|^0. Also d=2, B=Z/p trivial: |H^1| = p^2 > p = |B|^1.",
  checks=["checks/C14_H1_bound.py"],
  passes={"restate": "For all d>=1, G=Z_p^d and finite p-primary discrete G-modules B: |H^1(G,B)| <= |B|^d and |H^1(G,B)| <= |B|^{d(d-1)/2}.",
          "attack": "d=1 forces H^1=0, which fails for every B != 0. d=2 with trivial action fails. For d>=3 the second bound is weaker than the first and holds.",
          "proof_steps": "No proof (cited as BL09a Lemma 4.1). The second bound misquotes H^2 as H^1: WRONG.",
          "hypothesis_ledger": "The counterexample meets every hypothesis: Z/p is finite and p-primary, and the trivial action is continuous.",
          "cross_statement": "Remark 2.13 uses only the first bound, which is correct."},
  alternate_readings=["Read as a statement about H^2 (as in the cited source), the second inequality is true. As printed (H^1) it is false for d=1 and d=2."],
  prover_hint="refute", prover_note="d=1, B=ZMod p with trivial action: coboundaries vanish, and any nonzero homomorphism Z_p -> Z/p is a cocycle, so H^1 is nonzero."),
R(claim_id="C15", outcome="MISSING_HYPOTHESIS", error_detected=True, confidence=0.8, severity="minor", category="Missing hypothesis",
  defect_location="Remark 2.13 (l. 239); used in a proof at l. 472",
  exact_quote="Then the group \\( E[p^\\infty](K_d) \\) is finite [BL09a, Lemma 4.3].",
  missing_hypothesis="E non-isotrivial (j(E) not in F). The finiteness of E[p^inf](K_d) fails for isotrivial E.",
  stated_elsewhere="Non-isotriviality is assumed only in Part II / Section 5 (l. 56, 305-307, 590). At l. 647 the paper invokes Remark 2.13 with the justification 'Since E_1 and E_2 are non-isotrivial'. It is assumed neither in Section 2.6 nor in Theorem 1.1 / Prop. 4.6, whose proof uses Remark 2.13 at l. 472.",
  counterexample="p=5, K=F_5(t), E: y^2 = x^3+3x (constant, ordinary, #E(F_5)=10), K_1 = the arithmetic Z_5-extension K F_5^{(5)}. Then E[5^inf](K_1) contains E(F_{5^{5^n}})[5^inf] of order 5^{n+1} for every n, so it is infinite.",
  evidence="Remark 2.13 asserts that $E[p^\\infty](K_d)$ is finite for any $\\mathbb Z_p^d$-extension of $K$ and any $E$. Take $E$ constant and ordinary over $\\mathbb F_5$ with $5\\mid\\#E(\\mathbb F_5)$ (unit root $u\\equiv1\\bmod 5$), and take $K_d$ to be the arithmetic $\\mathbb Z_5$-extension (the constant-field tower). For ordinary E, $E(\\mathbb F_{q^m})[p^\\infty]$ is cyclic of order $p^{v_p(\\#E(\\mathbb F_{q^m}))}$. Script output:\n```\nE: y^2=x^3+3x+0, #E(F_5)=10, trace=-4, ordinary=True\nn=0: v_5(#E(F_5^(5^0))) = 1\nn=1: v_5(#E(F_5^(5^1))) = 2\nn=2: v_5(#E(F_5^(5^2))) = 3\nn=3: v_5(#E(F_5^(5^3))) = 4\n```\nSo $E[5^\\infty](K_1)\\supseteq\\bigcup_n E(\\mathbb F_{5^{5^n}})[5^\\infty]$ is infinite. This E has good reduction everywhere, so the hypotheses of Theorem 1.1 / Prop. 4.6 (arithmetic extension, good or split multiplicative reduction) do not exclude it, yet their proof relies on this remark (l. 472: 'which is finite and bounded independently of n by Remark 2.13'). The cited [BL09a] works with non-isotrivial curves, and the paper itself, at l. 647, gives non-isotriviality as the reason for finiteness. The second sentence of the remark (the bound by $|E[p^\\infty](K_d)|^d$) follows correctly from the first, correct, bound of Lemma 2.12 once finiteness holds.",
  checks=["checks/C15_constant_curve.py"],
  passes={"restate": "For any elliptic curve E/K and any Z_p^d-extension K_d/K with G=Gal(K_d/K): E[p^inf](K_d) is finite and |H^1(G,E[p^inf](K_d))| <= |E[p^inf](K_d)|^d.",
          "attack": "An isotrivial ordinary E with E(F_q)[p] != 0 and K_d arithmetic has infinite torsion. For non-isotrivial E a Z_p-extension inside the Igusa tower could also break the claim; BL09a presumably restricts ramification.",
          "proof_steps": "Finiteness: cited, with a hypothesis missing (WRONG as stated for general E). Bound: OK from the first inequality of Lemma 2.12.",
          "hypothesis_ledger": "Needs j(E) not in F (and BL09a's ramification conditions). Neither is stated in Section 2 or in Theorem 1.1.",
          "cross_statement": "l. 472 applies the remark in the setting of Thm 1.1, without non-isotriviality; l. 647 applies it with non-isotriviality. The false second bound of Lemma 2.12 is not used here."},
  alternate_readings=["If E is read as implicitly non-isotrivial throughout (stated only from Section 2.8 on), the remark is plausibly correct for the extensions considered, but then Theorem 1.1 silently needs that hypothesis."],
  prover_hint="unclear", prover_note="Arithmetic of elliptic curves over function fields is not in Mathlib. Informal witness: a constant ordinary curve with p | #E(F_q) over the constant Z_p-tower."),
R(claim_id="C18", confidence=0.88, checks=["checks/C18_HS_bookkeeping.py"],
  evidence="With $\\mathrm{cd}_p\\Gamma=1$, the HS spectral sequence gives $0\\to H^1(\\Gamma,H^{n-1})\\to H^n_{fl}(K,A)\\to H^0(\\Gamma,H^n)\\to0$. So $\\#H^n(K)=h^1(H^{n-1})h^0(H^n)$, and $\\chi_{fl}=\\prod_b(h^0(H^b)/h^1(H^b))^{(-1)^b}=\\chi(\\Gamma,H^0)\\chi(\\Gamma,H^1)^{-1}\\chi(\\Gamma,H^2)$, given $H^b_{fl}(K_\\infty,A)=0$ for $b\\ge3$. Script: `2000 random instances: chi_fl == chi(G,H2)*chi(G,H0)/chi(G,H1)  OK`. Caveats: (i) '(6)' is not a numbered equation in the manuscript (unresolved reference, presumably the HS display at l. 277-279). (ii) The identity means something only when all groups are finite, which Def. 2.19 builds in ('whenever the groups are finite'); e.g. for $A=\\mu_p$, $H^1_{fl}(K,\\mu_p)=K^\\times/K^{\\times p}$ is infinite. (iii) The vanishing of $H^{\\ge3}_{fl}(K_\\infty,A)$ is used without being stated.",
  passes={"restate": "For finite flat A/K, whenever all the relevant cohomology groups are finite: chi_fl(Spec K,A) = chi(G,H^2_fl(K_inf,A)) chi(G,H^0_fl(K_inf,A)) / chi(G,H^1_fl(K_inf,A)).",
          "attack": "Exponent and sign bookkeeping checked symbolically and on random orders. Boundary case H^1=H^2=0 gives chi_fl = chi(H^0), which is consistent.",
          "proof_steps": "HS degeneration (cd 1): OK. Order bookkeeping: OK. Vanishing of H^b for b>=3: GAP (standard flat cohomological dimension for fields of char p).",
          "hypothesis_ledger": "Finiteness is implicit via Defs 2.19 and 2.16. Gamma=Z_p is torsion-free, so it satisfies Def 2.16.",
          "cross_statement": "Unresolved reference '(6)'. Section 5 (l. 647) uses chi(Gamma,H^0)=1 for finite H^0, which is consistent since chi(Z_p, M)=1 for finite M."},
  prover_hint="prove", prover_note="Pure bookkeeping: from #H^n = h1_{n-1}*h0_n for n=0..3 (h_{-1}=1, h_3=1) the product telescopes; field_simp."),
R(claim_id="C22", confidence=0.85, checks=["checks/C22_rank_formula.py"],
  evidence="Coinvariant ranks: $\\mathrm{rank}_{\\mathbb Z_p}(\\Lambda/\\omega_n)=p^n$. $(\\Lambda/\\Phi_m)/\\omega_n$ has rank $\\deg\\Phi_m=\\varphi(p^m)$ if $m\\le n$ (since $\\Phi_m\\mid\\omega_n$) and is finite if $m>n$. With finite kernel and cokernel for $MW_n$ and for (8), $\\mathrm{rank}\\,E(L_n)=rp^n+\\sum_{m\\le n}e_m\\varphi(p^m)$. So $\\mathrm{rank}E(L_n)-\\mathrm{rank}E(L_{n-1})=\\varphi(p^n)(r+e_n)$ and $e_n=\\Delta_n/\\varphi(p^n)-r$. Since only finitely many $e_m$ are nonzero, $r=\\lim\\mathrm{rank}/p^n$. Script: `telescoping ... OK on 300 random instances`. Remarks: (i) finiteness of coker(MW_n) also needs coker(S_n) finite (Remark 3.1 / Tan10), not only ker(S_n) as the text says; this is a gap, covered by Remark 3.1 under its hypotheses. (ii) 'A(L_n)' in the formula for r should be E(L_n). (iii) 'the number between 1 <= i <= t satisfying i=n' should read #{i : c_i = n} (and t should be u). Cross-statement: Thm 1.1 / Prop. 4.6 drop the '-r'. That is consistent only because r=0 in the arithmetic case (Remark 4.4), and at n=0 they need rank E(L_{-1}):=0 together with $\\varphi(1)=1$.",
  passes={"restate": "Given (8) and finite kernel and cokernel of MW_n: r = lim rank E(L_n)/p^n and, for n>=1, e_n := #{i: c_i=n} = (rank E(L_n)-rank E(L_{n-1}))/phi(p^n) - r.",
          "attack": "Tried r>0 with e=0 and n=1, e_0>0, and large n; all consistent.",
          "proof_steps": "MW_n has finite kernel (via ker S_n): OK. Finite cokernel: GAP (needs coker S_n finite and Sha finite). Rank comparison: OK. Telescoping: OK.",
          "hypothesis_ledger": "Finiteness of Sha(E/L_n)[p^inf] is used for the cokernel; finiteness of ker S_n is used for the kernel.",
          "cross_statement": "Theorem 1.1 (l.27) and Prop 4.6 (l.524) state e_n without '-r'. That is valid when r=0 (Remark 4.4, arithmetic extension), so it is not a defect of this claim."},
  alternate_readings=["'e_n defined as the number between 1<=i<=t satisfying i=n' read as #{i : c_i = n} (the only sensible reading)."],
  prover_hint="prove", prover_note="Hypothesis: rank n = r p^n + sum_{m<=n} e m * totient(p^m). Subtract consecutive terms, use p^n - p^{n-1} = totient(p^n), divide."),
R(claim_id="C27", confidence=0.95, checks=[cyc],
  evidence="For $c>n\\ge0$, $\\Phi_c(1+T)$ and $\\omega_n=\\prod_{m\\le n}\\Phi_m$ are coprime over $\\mathbb Q_p$. $\\mathrm{Res}(\\Phi_c,\\omega_n)$ is a nonzero power of p that kills $\\mathbb Z_p[T]/(\\Phi_c,\\omega_n)$, and that module is finitely generated over $\\mathbb Z_p$, so it is finite. Sympy: e.g. `p=3 n=1 c=2: Res=27`, `p=5 n=2 c=3: Res=5^25`, all nonzero. Boundary $c\\le n$: $\\Phi_c\\mid\\omega_n$ (checked), so the coinvariants have rank $\\varphi(p^c)$, consistent with the split into $c_i\\le n$ and $c_i>n$. The c=0 worry does not arise because $c>n\\ge0$.",
  passes={"restate": "For integers c>n>=0, Lambda/(Phi_c, omega_n) is finite.",
          "attack": "Checked n=0, c=1 (Res=p), p=2, and the complementary case c<=n.",
          "proof_steps": "Stated without proof; the resultant argument is OK.",
          "hypothesis_ledger": "Uses only c>n.",
          "cross_statement": "Phi_c is as in l.19/198 (Phi_0=T); consistent."},
  prover_hint="prove", prover_note="Resultant/Bezout: a*Phi_c + b*omega_n = p^k in Z[X], so the quotient is a finitely generated Z_p-module killed by p^k; equivalently a quotient of Z_p[X]/Phi_c (free of rank phi(p^c)) killed by p^k."),
]
for r in rev:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper, r["claim_id"]
json.dump({"reviews": rev}, open(os.path.join(AUD, 'audit', 'adversary_A1.json'), 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)
print("written", len(rev))
