import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf8').read()
R = []


def rv(**k):
    base = dict(claim_id=None, outcome=None, error_detected=False, confidence=0.0, severity=None,
                category=None, defect_location=None, exact_quote=None, evidence="",
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
                passes={}, alternate_readings=[], prover_hint="unclear", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    if base['exact_quote']:
        assert base['exact_quote'] in paper, base['claim_id']
    R.append(base)


rv(claim_id="C05", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
   category="Invalid inference",
   defect_location="Remark 1.4 (l. 43), step deriving lambda = 0",
   exact_quote="then we can conclude that λ = 0 and hence the growth of Ж^S(A/Kₙ) stays bounded",
   evidence=(
       "The only link between $Ж^S(A/K_n)$ and Sha in the paper is the inclusion $Ж^S(A/K_n)\\subset Ш(A/K_n)[p^\\infty]$ (Remark 2.7). "
       "With $e_n=\\mu p^n+\\lambda n+O(1)$, $\\mu=0$, and $|Ш(A/K_n)[p^\\infty]|=p^{\\mu_1p^n+c}$, the inclusion gives only $\\lambda n+O(1)\\le\\mu_1p^n+c$, "
       "which for any $\\mu_1>0$ holds for every $\\lambda\\ge0$. Witness: $e_n=n$ ($\\mu=0,\\lambda=1$), $\\mu_1=1$, $c=0$; "
       "`checks/C05_lambda_not_forced.py` -> `True -> e_n = n satisfies e_n <= p^n for n = 0..59`. "
       "So $\\lambda=0$ follows only if $\\mu_1=0$ (Sha bounded), where the conclusion is immediate. Secondary gaps: the growth formula for $|Ж^S(A/K_n)|$ is asserted without source "
       "(Prop 3.3 gives it for $S(A/K_n)=Ш[p^\\infty]$, not for $Ж^S$, which is not the $\\Gamma_n$-coinvariants of a f.g. $\\Lambda$-module); Conjecture A concerns $\\mu(R^S(E/K_\\infty)^\\vee)$, "
       "and its transfer to the growth exponent of $Ж^S(A/K_n)$ is not argued; the last sentence switches from $A$ to $E$."),
   counterexample="mu = 0, lambda = 1 (e_n = n), mu_1 = 1, c = 0: every stated relation holds and lambda != 0",
   checks=["checks/C05_lambda_not_forced.py"],
   passes={
       "restate": "If |Zhe^S(A/K_n)| = p^{e_n}, e_n = mu p^n + lambda n + O(1), mu = 0, and |Sha(A/K_n)[p^inf]| = p^{mu_1 p^n + c}, then lambda = 0 and Zhe^S(E/K_inf) is finite.",
       "attack": "Subgroup inclusion gives an upper bound only; mu_1 > 0 leaves lambda unconstrained.",
       "proof_steps": "growth formula for Zhe^S: GAP (unsourced); mu = 0 via Conj A: GAP; lambda = 0: WRONG unless mu_1 = 0; bounded orders => Zhe^S(K_inf) finite: OK.",
       "hypothesis_ledger": "Sha growth p^{mu_1 p^n + c}: used only as an upper bound; mu_1 = 0 is never assumed.",
       "cross_statement": "Remark 2.7 is the only bridge; Prop 3.3 is about S(A/K_n), not Zhe^S."},
   alternate_readings=["If mu_1 is meant to be 0 (Sha bounded) the claim survives trivially; with mu_1 arbitrary, as written, lambda = 0 does not follow."],
   prover_hint="refute",
   prover_note="Exponent-level abstraction: e_n = n <= p^n with mu = 0, mu_1 = 1 shows lambda = 0 is not forced.")

rv(claim_id="C07", outcome="PROOF_DEFECT", error_detected=True, confidence=0.78, severity="critical",
   category="Invalid inference",
   defect_location="proof of Theorem 5.1, to which Theorem 1.6 defers (l. 598 with eq. (11), l. 640-644); statement of Theorem 5.1 (l. 590)",
   exact_quote="We start by showing that ker(f₁) and coker(f₁) are both finite and therefore annihilated by a power of p.",
   evidence=(
       "Theorem 1.6 has no proof of its own; it is Theorem 5.1. Three defects. "
       "**(1) The proof proves too much.** It establishes that $\\ker f_1$, $\\operatorname{coker} f_1$ are finite. Dualising $0\\to\\ker f_1\\to S(E_1/K_\\infty)\\to S(E_2/K_\\infty)\\to\\operatorname{coker}f_1\\to0$ and using Prop 2.18 "
       "(equality: all modules torsion) gives $\\mu(S(E_2)^\\vee)-\\mu(S(E_1)^\\vee)=\\mu(\\operatorname{coker}f_1^\\vee)-\\mu(\\ker f_1^\\vee)=0$, since a finite module has $\\mu=0$ (Def 2.14: every graded piece finite, $\\Omega$-rank 0). "
       "Equivalently, for $\\Gamma\\cong\\mathbb Z_p$ and finite $M$, $|H^0|=|\\ker(\\gamma-1)|=|\\operatorname{coker}(\\gamma-1)|=|H^1|$, so $\\chi(\\Gamma,M)=1$ "
       "(`checks/C07_finite_euler_char.py`: `30 random finite Gamma-modules: chi(Gamma, M) = |H^0|/|H^1| = 1 in every case`); the LHS of (11) is identically 1. "
       "If the finiteness steps were correct, the argument would show $\\mu(S(E_2)^\\vee)=\\mu(S(E_1)^\\vee)$ for every such isogeny, i.e. $\\operatorname{ord}_p\\chi_{fl}=0$ always, contradicting the paper's claim (l. 63) that positive $\\operatorname{ord}_p$ yields positive $\\mu$. "
       "So the chain finiteness -> (11) -> Remark 2.20 cannot yield the stated, non-trivial formula. "
       "**(2) The RHS is not defined as written.** Def 2.19 defines $\\chi_{fl}(S,N)$ only when all $H^i_{fl}(S,N)$ are finite. For $S=\\operatorname{Spec}K$, $K$ a global function field, and $N\\neq0$ finite flat of $p$-power order, $H^1_{fl}$ is infinite: "
       "$H^1(K,\\mathbb Z/p)=K/\\wp(K)$ (Artin-Schreier), $H^1_{fl}(K,\\mu_p)=K^\\times/K^{\\times p}$, $H^1_{fl}(K,\\alpha_p)=K/K^p$. The same holds over $K_\\infty$, so $\\chi(\\Gamma,H^1_{fl}(K_\\infty,A))$ in (11) and Remark 2.20 is undefined, and $\\ker f_2$, built from $H^1_{fl}(K_\\infty,A)$, need not be finite. "
       "**(3) Hypothesis mismatch.** Theorem 1.6 assumes $H^2_{fl}(K_\\infty,E_i[p^\\infty])=0$; Theorem 5.1 (l. 590) prints $H^1_{fl}$; the proof uses $H^2$ (l. 615, 640). $H^1_{fl}(K_\\infty,E_i[p^\\infty])=0$ would force the Selmer groups to vanish, so the 5.1 version is a typo. "
       "The proof also misquotes Cor 2.17 as $\\mu(M)=\\operatorname{ord}_p\\chi(\\Gamma,M[p^\\infty]^\\vee)$."),
   checks=["checks/C07_finite_euler_char.py"],
   passes={
       "restate": "E1, E2 non-isotrivial over K, phi: E1 -> E2 of degree p^r, H^2_fl(K_inf, E_i[p^inf]) = 0 => mu(S(E2/K_inf)^dual) - mu(S(E1/K_inf)^dual) = ord_p chi_fl(Spec K, ker phi).",
       "attack": "chi_fl over Spec K needs finite flat cohomology of A over a field: fails. Finite ker/coker of f1 force the mu-difference to 0.",
       "proof_steps": "dual SES + Prop 2.18: OK; ker f1, coker f1 finite: GAP (ker f2 involves infinite H^1_fl(K_inf, A)); chi(Gamma, finite) = 1 so (11) = 1: then the difference is 0, WRONG link to a nonzero RHS; Remark 2.20 with infinite H^1: undefined.",
       "hypothesis_ledger": "H^2 = 0: used for H^1(Gamma, H^1(K_inf, E[p^inf])) = 0 and in (11). Non-isotrivial: finiteness of E_i(K_inf)[p^inf]. Unstated and false: finiteness of H^i_fl(K_inf, A), H^i_fl(K, A).",
       "cross_statement": "Thm 1.6 (H^2) vs Thm 5.1 (H^1) inconsistent; Def 2.19 finiteness requirement fails on Spec K; Cor 2.17 misquoted in the proof."},
   alternate_readings=["chi_fl over the complete curve C_K with a finite flat model of ker phi (as in TW11 / LLS+21): the RHS becomes defined, but the given proof (Hochschild-Serre for K_inf/K on Spec K) does not prove that version, and defect (1) remains."],
   prover_hint="unclear",
   prover_note="Not formalisable; the checkable core is chi(Z_p, finite M) = 1 and mu(finite) = 0, which make the proof's finiteness claim force a zero difference.")

rv(claim_id="C08", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.72,
   evidence=(
       "Read literally ('independent of every S') it is false in general: for $S\\subset S'$, $R^{S'}\\subset R^S$ with strictly stronger local conditions at the added primes. "
       "The next sentence ('we cannot determine this set $S$ explicitly') shows the meaning intended, as in [GJS22, Remark 3.2]: $R^S$ stabilises once $S$ is large. That holds: $S\\subset S'$ gives a surjection $R^S(A/L_\\infty)^\\vee\\to R^{S'}(A/L_\\infty)^\\vee$, "
       "and the kernels form a family of submodules of a f.g. module over the Noetherian ring $\\mathbb Z_p[[G]]$; a maximal kernel exists and is attained for every larger $S$. The citation itself could not be checked."),
   passes={
       "restate": "For L_inf/K p-adic Lie with G p-torsion-free, there is S_0 with R^S(A/L_inf) = R^{S_0}(A/L_inf) for every S containing S_0.",
       "attack": "Literal 'all S' reading fails; stabilisation reading survives via ACC.",
       "proof_steps": "dual surjections + Noetherian maximal element: OK (needs R^S dual f.g., standard).",
       "hypothesis_ledger": "no p-torsion: gives a Noetherian domain; Noetherianity alone suffices.",
       "cross_statement": "Consistent with Remark 2.3; the lead 'only for S large enough' matches the intended reading."},
   alternate_readings=["literal: independent of all S (false)", "intended: stabilises for S large (true)"],
   prover_hint="unclear",
   prover_note="Arithmetic objects; under the stabilisation reading it is ACC in a Noetherian module.")

rv(claim_id="C10", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.88,
   evidence=(
       "With $I=\\operatorname{im}(A(L)\\otimes\\mathbb Q_p/\\mathbb Z_p\\to S(A/L))$ and $M^S=R^S\\cap I$: $Ж^S=R^S/(R^S\\cap I)\\cong(R^S+I)/I\\subset S/I\\cong Ш(A/L)[p^\\infty]$ (second isomorphism theorem). "
       "$M^S=R^S\\cap I$ follows from (2) and Def 2.5, since the localisation of a global Kummer class is the local Kummer class. 'Subset' means an injection."),
   passes={
       "restate": "For finite L/K, Zhe^S(A/L) injects into Sha(A/L)[p^inf].",
       "attack": "Pure group theory; no counterexample possible.",
       "proof_steps": "intersection description: OK; second isomorphism theorem: OK",
       "hypothesis_ledger": "k >= 1 unused (harmless).",
       "cross_statement": "Consistent with Def 2.5, 2.6 and (2)."},
   prover_hint="prove",
   prover_note="Abstract form: for subgroups R, I of S, R/(R cap I) embeds in S/I.")

rv(claim_id="C16", outcome="PROOF_DEFECT", error_detected=True, confidence=0.70, severity="minor",
   category="Sign/Arithmetic error",
   defect_location="Corollary 2.17 (l. 257-263) read with Definition 2.16 (l. 249-253)",
   exact_quote="\\chi(G, M) := \\prod_{i \\geq 0} (\\# H^i(G, M))^{(-1)^i}.",
   evidence=(
       "The lead (Howson needs G pro-p) is not a defect: a compact p-adic Lie group with no non-trivial element of finite order is pro-p (an open pro-p subgroup exists; a prime l != p dividing the index would give a non-trivial finite l-Sylow subgroup, hence torsion). "
       "The sign is the issue. Def 2.16 defines $\\chi(G,M)$ through the cohomology $H^i(G,M)$ of the compact module $M$, whereas Howson's Cor 1.7 uses homology $H_i(G,M)$, equivalently $H^i(G,M^\\vee)$. With the paper's definition, take $G=\\Gamma\\cong\\mathbb Z_p$ and $M=\\Lambda/p=\\mathbb F_p[[T]]$, which satisfies every hypothesis: "
       "$H^0=\\ker T=0$, $H^1=\\operatorname{coker}T=\\mathbb F_p$, so $\\chi(\\Gamma,M[p^\\infty])=p^{-1}$ and $\\operatorname{ord}_p=-1$, while $\\mu(M)=1$ by Def 2.14. "
       "`checks/C16_sign_convention.py`: `chi(Gamma, M) = |H^0|/|H^1| = 1/p -> ord_p = -1, while mu(Lambda/p) = 1 (Def 2.14)`; with homology or the dual, `chi = p, ord_p = +1 = mu`. "
       "The proof of Theorem 5.1 (l. 598) quietly uses the dual version $\\operatorname{ord}_p\\chi(\\Gamma,M[p^\\infty]^\\vee)$, which is the correct one. Also $\\operatorname{ord}_p$ is described as 'the maximum power of p which divides', which is meaningless for a rational $\\chi$; the p-adic valuation is meant."),
   counterexample="G = Gamma ~ Z_p, M = Lambda/p: mu(M) = 1, ord_p chi(Gamma, M) = -1 under Def 2.16",
   checks=["checks/C16_sign_convention.py"],
   passes={
       "restate": "G compact p-adic Lie, torsion-free; M f.g. Lambda(G)-module => mu(M) = ord_p chi(G, M[p^inf]) with chi as in Def 2.16.",
       "attack": "Gamma = Z_p, M = Lambda/p gives -1 vs 1 under cohomology of compact M.",
       "proof_steps": "cited from Howson; convention changed homology -> cohomology without dualising.",
       "hypothesis_ledger": "torsion-free => pro-p, so Lambda(G) is a Noetherian domain (Howson's setting).",
       "cross_statement": "Thm 5.1's proof uses chi(Gamma, M[p^inf]^dual), inconsistent with Cor 2.17 as printed but consistent with Howson."},
   alternate_readings=["H^i(G, M) read as Howson's homology H_i(G, M), or as cohomology of M^dual: the corollary is correct.",
                       "H^i(G, M) read literally as continuous cohomology of the compact module (Def 2.16): the sign is wrong."],
   prover_hint="refute",
   prover_note="Under Def 2.16, Gamma = Z_p and M = F_p[[T]] gives H^0 = 0, H^1 = F_p: ord_p chi = -1 != mu = 1.")

rv(claim_id="C17", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8,
   evidence=(
       "$\\mu$ depends only on $M(p)=M[p^\\infty]$ and is additive and monotone on f.g. $p$-primary modules. From $0\\to A\\to B\\to C\\to0$ one gets $0\\to A(p)\\to B(p)\\to C(p)$, hence $\\mu(B)=\\mu(A)+\\mu(\\operatorname{im})\\le\\mu(A)+\\mu(C)$. "
       "When $B$ is torsion the cokernel of $B(p)\\to C(p)$ embeds in $(A/A(p))/p$-type quotients of a torsion module without $p$-torsion, which has $\\mu=0$, so equality holds. "
       "Sanity: $0\\to\\Lambda\\xrightarrow{p}\\Lambda\\to\\Lambda/p\\to0$ gives $0<0+1$ (strict, B not torsion); $0\\to\\Lambda/p\\to\\Lambda/p^2\\to\\Lambda/p\\to0$ gives $2=1+1$. "
       "'B torsion implies A, C torsion' is correct. The citation itself could not be checked."),
   passes={
       "restate": "G torsion-free; 0 -> A -> B -> C -> 0 f.g. Lambda(G)-modules => mu(B) <= mu(A) + mu(C), with equality if B is torsion.",
       "attack": "Small examples over Lambda = Z_p[[T]] are consistent in both regimes.",
       "proof_steps": "cited; the sketch above is OK.",
       "hypothesis_ledger": "torsion-free (hence pro-p) needed for Omega(G)-ranks.",
       "cross_statement": "Used in Thm 5.1 with S(E_i/K_inf)^dual torsion: within its equality regime."},
   prover_hint="unclear",
   prover_note="Iwasawa algebras of p-adic Lie groups are not in Mathlib; for G = Z_p it reduces to additivity of the p-primary length.")

rv(claim_id="C19", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
   category="Misapplied result",
   defect_location="Proposition 3.3 (l. 329-333), the bound nu >= 0, and its one-line proof (l. 335)",
   exact_quote="then there exists $\\mu, \\lambda, \\nu \\geq 0$, such that",
   evidence=(
       "The structure theory of f.g. torsion $\\Lambda$-modules (Iwasawa's theorem, [Gre01]) gives $\\mu,\\lambda\\ge0$ and $\\nu\\in\\mathbb Z$, not $\\nu\\ge0$. Witness at the module level: $p=3$, $X=\\Lambda/(f)$ with $f=T^{10}+3$ (distinguished, Eisenstein; $f$ is prime to every $\\omega_n$, so all $X/\\omega_nX$ are finite). "
       "Then $|X/\\omega_nX|=3^{v_3(\\operatorname{Res}(f,\\omega_n))}$, and `checks/C19_negative_nu.py` prints `0 e_n = 1`, `1 e_n = 3`, `2 e_n = 9  e_n - 10n = -11`, `3 e_n = 19  e_n - 10n = -11`, `4 e_n = 29  e_n - 10n = -11`, "
       "i.e. $e_n=10n-11$ for $n\\ge2$: $\\mu=0,\\lambda=10,\\nu=-11<0$. If $S(A/K_\\infty)^\\vee\\cong X$ with trivial kernels and cokernels, the proposition's hypotheses hold and its conclusion $\\nu\\ge0$ fails. In the arithmetic setting $\\#S(A/K_n)=\\#S(A/K_\\infty)^{\\Gamma_n}\\cdot\\#\\ker/\\#\\operatorname{coker}$, so a constant cokernel lowers $\\nu$ further. "
       "Second gap: 'finite and bounded' kernels and cokernels do not by themselves make $\\#\\ker S_n^A/\\#\\operatorname{coker}S_n^A$ eventually constant, which an exact formula for $n\\gg0$ needs. In this setting it is fillable: $\\ker=H^1(\\Gamma_n,A(K_\\infty)[p^\\infty])$ stabilises. "
       "The rest is fine: $A(K_n)$ finite gives $A(K_n)\\otimes\\mathbb Q_p/\\mathbb Z_p=0$, hence $S(A/K_n)=Ш(A/K_n)[p^\\infty]$."),
   counterexample="p = 3, X = Z_3[[T]]/(T^10 + 3): |X/omega_n X| = 3^{10n - 11} for n >= 2, so nu = -11",
   checks=["checks/C19_negative_nu.py"],
   passes={
       "restate": "Bounded finite ker/coker of S_n^A, and A(K_n), Sha(A/K_n)[p^inf] finite for all n => there are mu, lambda, nu >= 0 with #S(A/K_n) = #Sha(A/K_n)[p^inf] = p^{p^n mu + n lambda + nu} for n >> 0.",
       "attack": "Eisenstein distinguished polynomial of large degree gives negative nu.",
       "proof_steps": "S = Sha[p^inf] from finite A(K_n): OK; X = S(K_inf)^dual f.g. torsion with finite X_{Gamma_n}: OK; Iwasawa formula: OK with nu in Z; nu >= 0: WRONG (not given by the cited result); eventual constancy of ker/coker orders: GAP (fillable).",
       "hypothesis_ledger": "boundedness used; finiteness of A(K_n) and Sha used; nothing yields nu >= 0.",
       "cross_statement": "Remark 1.4 applies the same growth formula to Zhe^S, which Prop 3.3 does not cover."},
   alternate_readings=["'mu, lambda >= 0, nu in Z' (the standard statement): true, with the eventual-constancy gap fillable."],
   prover_hint="refute",
   prover_note="Module-level witness: v_3(Res(T^10+3, (1+T)^{3^n}-1)) = 10n - 11 for n >= 2.")

rv(claim_id="C41", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="critical",
   category="Misapplied result",
   defect_location="Remark 5.2 (l. 654), last sentence",
   exact_quote="As we know that the order of the kernel of isogeny equals its separable degree",
   evidence=(
       "Theorem 5.1's RHS is $\\operatorname{ord}_p\\chi_{fl}(\\operatorname{Spec}K,A)$ with $A=\\ker\\varphi$ the kernel as a finite flat group scheme. "
       "The fact quoted (the number of $\\bar K$-points of $\\ker\\varphi$ equals $\\deg_s\\varphi$) concerns points only. For $\\varphi=\\mathrm{Fr}_q$, $\\deg_s=1$, so $\\ker\\varphi(\\bar K)=0$, but the group scheme $\\ker\\mathrm{Fr}_q$ has order $q=\\deg\\mathrm{Fr}_q$ and is infinitesimal and non-trivial "
       "(for ordinary $E$ it is a twist of $\\mu_{q}$-type, for supersingular fibres $\\alpha_p$-type pieces), so flat cohomology does not vanish: e.g. $H^1_{fl}(K,\\mu_p)=K^\\times/K^{\\times p}\\neq0$, $H^1_{fl}(K,\\alpha_p)=K/K^p\\neq0$. "
       "Nothing in the remark gives $\\operatorname{ord}_p\\chi_{fl}(\\operatorname{Spec}K,\\ker\\mathrm{Fr}_q)=0$, and these groups are infinite, so $\\chi_{fl}$ is not even defined (Def 2.19). The equality $\\mu(S(E^{(q)}/K_\\infty)^\\vee)=\\mu(S(E/K_\\infty)^\\vee)$ therefore does not follow from Theorem 5.1. "
       "It also runs against the known behaviour over the arithmetic $\\mathbb Z_p$-extension, where Frobenius twisting changes the Selmer $\\mu$-invariant (cf. [LLS+21], cited in Remark 1.7). The defect in Theorem 5.1 itself (C07/C34) is separate."),
   passes={
       "restate": "E non-isotrivial, q = p^r, Fr_q: E -> E^{(q)} => mu(S(E^{(q)}/K_inf)^dual) = mu(S(E/K_inf)^dual), via Thm 5.1.",
       "attack": "ker Fr_q is a non-trivial infinitesimal group scheme of order q; its flat cohomology over K is non-zero and infinite.",
       "proof_steps": "apply Thm 5.1: needs the H^2 hypothesis, never checked for E, E^{(q)} (GAP); 'order of kernel = separable degree': WRONG for group schemes; chi_fl = 1: does not follow.",
       "hypothesis_ledger": "H^2_fl(K_inf, E_i[p^inf]) = 0 required by Thm 5.1 is not mentioned.",
       "cross_statement": "Thm 5.1 uses chi_fl of the group scheme ker(phi), and its proof writes A = ker(phi(p)) on p-divisible groups, so the scheme, not the point group, is what counts."},
   alternate_readings=["If A were read as the étale point group ker(phi)(K^sep) = 0, chi_fl would be 1, but that is not the object in Theorem 5.1 (the proof uses the SES 0 -> A -> E1[p^inf] -> E2[p^inf] -> 0 of flat sheaves, which is exact only with A the scheme-theoretic kernel)."],
   prover_hint="refute",
   prover_note="Point count vs group-scheme order: ker Fr_q has order q, so the vanishing of ord_p chi_fl is not justified.")

out = os.path.join(AUD, 'audit', 'adversary_A4.json')
with open(out, 'w', encoding='utf8') as fh:
    json.dump({"reviews": R}, fh, ensure_ascii=False, indent=1)
print("wrote", out, len(R))
