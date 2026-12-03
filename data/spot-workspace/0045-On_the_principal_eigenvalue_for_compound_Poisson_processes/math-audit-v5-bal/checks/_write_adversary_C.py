import json
paper=open(r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0045-On_the_principal_eigenvalue_for_compound_Poisson_processes\paper.md",encoding="utf8").read()
num = """s=0.1: kappa1=0.961203 alpha=0.920212 lambda_true=0.038797 decay(Q)=0.038797 paper r(1-alpha)=0.079788
s=0.25: kappa1=0.831740 alpha=0.800532 lambda_true=0.168260 decay(Q)=0.168260 paper r(1-alpha)=0.199468
s=0.5: kappa1=0.616231 alpha=0.609548 lambda_true=0.383769 decay(Q)=0.383769 paper r(1-alpha)=0.390452
s=1.0: kappa1=0.369171 alpha=0.368746 lambda_true=0.630829 decay(Q)=0.630829 paper r(1-alpha)=0.631254"""
R=[]
R.append(dict(claim_id="C02",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.92,severity="critical",
 category="Counterexample",defect_location="(2.1), l. 39 (both the inequality and the equality, via Theorem 2.1, l. 31)",
 exact_quote="λ_1^X(D) ≥ (r / |D|) ∫_{D^*} ∫_{(D^*)^c} j^*(y − x) dy dx = λ_1^{X^*}(D^*)",
 evidence=("The killed generator on $L^2(D)$ is $-r(I-K)$ with $Kf(x)=\\int_D j(y-x)f(y)dy$ (bounded, compact, self-adjoint), so "
  "$\\lambda_1=r(1-\\kappa_1)$, $\\kappa_1=\\sup_f\\langle Kf,f\\rangle/\\|f\\|^2$. The paper's value is $r(1-\\alpha)$ with "
  "$\\alpha=\\langle K1,1\\rangle/|D|$, the Rayleigh quotient at $f=1$; hence $\\lambda_1\\le r(1-\\alpha)$, with equality iff $K1$ is constant on $D$, "
  "which fails generically. Take $d=1$, $D=D^*=(-1/2,1/2)$, $j=j^*$ the $N(0,s^2)$ density (symmetric, radial, strictly decreasing, finite variance, "
  "integrable characteristic function), $r=1$. Then $X^*=X$ and (2.1) would give $\\lambda_1^X(D)\\ge r(1-\\alpha)=\\lambda_1^X(D)$. "
  "Nystrom (400-pt Gauss-Legendre) and the directly computed decay rate of $Q_D(t)=\\langle e^{-rt(I-K)}1,1\\rangle$ give:\n```\n"+num+"\n```\n"
  "So for $s=0.1$: $\\lambda_1=0.0388<0.0798=(r/|D|)\\int_{D^*}\\int_{(D^*)^c}j^*$. Both the '$\\ge$' and the '$=\\lambda_1^{X^*}(D^*)$' in (2.1) fail. "
  "Root cause is Theorem 2.1 (C01): Lemma 4.5 uses Lemma 4.4 (conditioning on $S_n\\in D$ only) to describe $S_n$ conditioned on $\\bigcap_{k\\le n}\\{S_k\\in D\\}$, "
  "whose limit is the quasi-stationary law $\\propto\\varphi_1$, not uniform. The end-to-end inequality $\\lambda_1^X(D)\\ge\\lambda_1^{X^*}(D^*)$ is still true (by [1] / Riesz on the Rayleigh quotient)."),
 missing_hypothesis=None,stated_elsewhere=None,
 counterexample="d=1, D=(-1/2,1/2), j = N(0,0.01) density, r=1: lambda_1 = 0.03880 but middle term of (2.1) = 0.07979",
 checks=["checks/C02_eigenvalue_vs_formula.py"],
 passes=dict(restate="lambda_1^X(D) >= (r/|D|) int_{D*}int_{(D*)^c} j*(y-x) = lambda_1^{X*}(D*), derived from Thm 2.1 + Riesz (C03).",
  attack="D=D*, j=j* Gaussian: (2.1) reduces to Thm 2.1's formula, which numerics refute (lambda_true < r(1-alpha)).",
  proof_steps="int_D int_{D^c} j = |D| - int_D int_D j (uses int j=1): OK; Riesz C03: OK; Thm 2.1 for X on D: WRONG; Thm 2.1 for X* on D*: WRONG.",
  hypothesis_ledger="Condition 4.1 for X* (j* symmetric pdf) holds; item 2 missing from text but Gaussian satisfies any natural version (Var<inf, |phi|^k integrable).",
  cross_statement="Inherits C01 defect; the Rayleigh principle gives lambda_1 <= r(1-alpha) in general, the opposite of what the first inequality needs."),
 alternate_readings=["Reading (2.1) as only the outer inequality lambda^X(D) >= lambda^{X*}(D*): true (by [1]), but the displayed middle term and the equality are false."],
 prover_hint="refute",prover_note="Witness D=(-1/2,1/2), Gaussian j: Rayleigh quotient at 1 is strictly below kappa_1 because K1 is non-constant on D.",
 new_claim_suggested=None))
R.append(dict(claim_id="C03",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.92,severity=None,category=None,defect_location=None,exact_quote=None,
 evidence="Riesz rearrangement with $f=h=1_D$, $g=j$: $\\int\\int 1_D(x)j(y-x)1_D(y)\\le\\int\\int 1_{D^*}(x)j^*(y-x)1_{D^*}(y)$, using $(1_D)^*=1_{D^*}$. $j\\ge0$ integrable, so level sets $\\{j>t\\}$ have finite measure for $t>0$. Hypotheses of [8, Thm 3.7/3.9] hold.",
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[],
 passes=dict(restate="int_D int_D j(y-x) <= int_{D*}int_{D*} j*(y-x).",attack="D a ball, j already symmetric decreasing: equality, consistent.",
  proof_steps="Direct citation: OK.",hypothesis_ledger="nonneg, finite-measure level sets: from j pdf.",cross_statement="Consistent with (3.4) and l.124-127."),
 alternate_readings=[],prover_hint="prove",prover_note="Cite Riesz with f=h=1_D, g=j; not available in Mathlib directly.",new_claim_suggested=None))
R.append(dict(claim_id="C04",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.8,severity=None,category=None,defect_location=None,exact_quote=None,
 evidence=("Statement is true: with $\\kappa_1(D)=\\sup\\langle K_Df,f\\rangle/\\|f\\|^2$, Riesz gives $\\langle K_D f,f\\rangle\\le\\langle K^*_{D^*}f^*,f^*\\rangle$ and $\\|f^*\\|=\\|f\\|$, so "
  "$\\kappa_1(D)\\le\\kappa_1^*(D^*)$, i.e. $\\lambda_1^X(D)\\ge\\lambda_1^{X^*}(D^*)$; also [1, Cor. 5.5]. The paper's proof 'follows from (2.1)' routes through the false middle term of (2.1) (defect reported on C02), "
  "but the outer inequality survives via [1], which the paper cites at l. 41. Under the hypothesis (j radial, strictly decreasing) $j^*=j$ and $X^*=X$, so this is Faber-Krahn for the same process."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=["checks/C02_eigenvalue_vs_formula.py"],
 passes=dict(restate="j radial strictly decreasing => lambda_1^X(D) >= lambda_1^{X*}(D*).",attack="D=D*: equality; numerics consistent.",
  proof_steps="'follows from (2.1)': GAP (middle of (2.1) false), repaired by Rayleigh+Riesz or [1].",hypothesis_ledger="strict decrease not needed for the inequality.",
  cross_statement="Depends on C02's defective chain; the endpoints of the chain are true."),
 alternate_readings=[],prover_hint="prove",prover_note="Variational characterisation of kappa_1 plus Riesz on <Kf,f>; do not use Thm 2.1's formula.",new_claim_suggested=None))
R.append(dict(claim_id="C05",outcome="PROOF_DEFECT",error_detected=True,confidence=0.72,severity="minor",category="Invalid inference",
 defect_location="proof of Corollary 2.2, l. 50 (equality case)",
 exact_quote="The proof for the equality cases follows from the equality case of strict rearrangement inequality [8, Theorem 3.9].",
 evidence=("The equality case is obtained by forcing equality in (2.1), i.e. equality in Riesz for $f=h=1_D$. That characterises equality of $\\lambda_1$ only if Theorem 2.1's formula $\\lambda_1=r(1-\\langle K1,1\\rangle/|D|)$ holds. "
  "That formula is false (C02 counterexample: $D=(-1/2,1/2)$, Gaussian $j$, $\\lambda_1=0.0388\\ne0.0798$), so the stated argument does not prove the 'only if'. "
  "The conclusion is still true up to null sets by another route: with $\\varphi>0$ the principal eigenfunction on $D$ ($j>0$ everywhere since it is strictly radially decreasing), "
  "$\\kappa_1(D)=\\langle K\\varphi,\\varphi\\rangle\\le\\langle K\\varphi^*,\\varphi^*\\rangle\\le\\kappa_1(D^*)$, and equality forces $\\varphi=\\varphi^*(\\cdot-y)$ by the strict Riesz equality case, so $D$ is a.e. a translate of $D^*$. "
  "Second, literally: 'D is a ball' omits 'up to measure zero'. $D=B(0,1)\\setminus\\{0\\}$ is bounded and open, has the same $\\lambda_1$ (the eigenvalue depends on $D$ only a.e., since the jump law has a density), but is not a ball. The paper uses the charitable (a.e.) reading elsewhere (Thm 2.3, Thm 3.1), so this is not counted as the finding."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=["checks/C02_eigenvalue_vs_formula.py"],
 passes=dict(restate="j radial strictly decreasing: lambda_1^X(D)=lambda_1^{X*}(D*) iff D is a ball (a.e.).",
  attack="D = ball minus a point: literal 'only if' fails; the a.e. reading survives.",
  proof_steps="Equality in (2.1) => equality in Riesz with 1_D: WRONG (relies on false Thm 2.1); strict Riesz => D translate of D*: OK given the previous step.",
  hypothesis_ledger="strict decrease used for strict Riesz; open/bounded fine.",cross_statement="Inherits the C01/C02 defect."),
 alternate_readings=["literal set equality: false (ball minus a point)","up to null sets: true, but not by the given proof"],
 prover_hint="prove",prover_note="Prove the a.e. version via the eigenfunction Rayleigh quotient and strict Riesz; Thm 2.1's formula must not be used.",
 new_claim_suggested=None))
R.append(dict(claim_id="C09",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.95,severity=None,category=None,defect_location=None,exact_quote=None,
 evidence="sympy: $\\sum_n e^{-rt}(rt)^n z^n/n!=e^{rt(z-1)}$, difference 0. $1-\\phi(\\xi)=\\int(1-e^{i\\xi y})\\mu(dy)$ since $\\mu(\\mathbb R^d)=1$. Numeric check (J uniform on [-1,1], rt=1.7): xi=0.3: 0.974934006822069 both sides; xi=2: 0.395700689861048; xi=7.5: 0.225962398486393. The middle equalities use independence of N and J. Levy measure $r\\mu$ is consistent with the l.65 form (the drift absorbs the compensator).",
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=["checks/C09_charfn_series.py"],
 passes=dict(restate="E e^{i xi X_t} = exp(-rt int (1-e^{i xi y}) mu(dy)).",attack="t=0, phi=1, complex phi: all fine.",proof_steps="all OK",hypothesis_ledger="mu probability; N indep of J.",cross_statement="consistent with the l.62 definition of psi."),
 alternate_readings=[],prover_hint="prove",prover_note="Exponential series: sum e^{-a} a^n z^n/n! = exp(-a(1-z)).",new_claim_suggested=None))
R.append(dict(claim_id="C37",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.88,severity="minor",category="Counterexample",
 defect_location="Section 4.1, l. 163",
 exact_quote="is the probability density function for \\( X_t \\).",
 evidence=("$P(X_t=0)\\ge P(N_t=0)=e^{-rt}>0$, while $\\int_{\\{0\\}}p\\,dx=0$ for any function $p$, so $X_t$ has no Lebesgue density. The $n=0$ term $j^{\\otimes 0}$ only makes sense as $\\delta_0$. Monte Carlo ($r=t=1$, Gaussian jumps): empirical $P(X_t=0)=0.36727$ vs $e^{-1}=0.36788$. "
  "Correct statement: the law of $X_t$ is $e^{-rt}\\delta_0+\\sum_{n\\ge1}e^{-rt}(rt)^n/n!\\,j^{*n}(x)dx$. The display at l.166-167 with $n=0$ also gives $1_A(0)$, not $\\int_A j^{\\otimes0}$. "
  "Minor because the main proofs use $A(x,n,D)$, not $p(t,x)$; the assumption at l.87 that 'Y admits a transition density' fails for compound Poisson processes for the same reason."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample="Any r,t>0: P(X_t = 0) >= e^{-rt} > 0 = Lebesgue measure of {0}",
 checks=["checks/C37_atom.py"],
 passes=dict(restate="p(t,.) = sum_{n>=0} e^{-rt}(rt)^n/n! j^{*n} is a Lebesgue density of X_t.",attack="atom at 0 from N_t=0.",
  proof_steps="Conditioning on N_t: OK for n>=1; n=0 term: WRONG (Dirac mass).",hypothesis_ledger="Condition 4.1 gives a density of J_1 only.",cross_statement="Conflicts with the l.87 assumption of a transition density; Remark 4.2 has the same issue."),
 alternate_readings=["j^{otimes 0} := delta_0 and 'density' w.r.t. Lebesgue+delta_0: then true, but not a pdf as stated"],
 prover_hint="refute",prover_note="Witness: the event {X_t=0} has probability >= e^{-rt} but Lebesgue measure 0.",new_claim_suggested=None))
R.append(dict(claim_id="C36",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.75,severity=None,category=None,defect_location=None,exact_quote=None,
 evidence=("Matches Burchard (Ann. Math. 1996) Thm 1: for $|\\alpha-\\beta|<\\gamma<\\alpha+\\beta$, equality iff a.e. $A=a+\\alpha\\mathcal E$, $B=b+\\beta\\mathcal E$, $C=c+\\gamma\\mathcal E$ with $c=a+b$ (Burchard writes $a-\\alpha E$ etc., which is the same since $E$ is centered and symmetric). "
  "Degenerate case $\\gamma\\ge\\alpha+\\beta$: equality iff $A+B\\subset C$ a.e. (both sides equal $|A||B|$). One imprecision: 'permute the three sets'. $\\mathcal J$ is invariant only under permutations combined with reflections (e.g. $\\mathcal J(A,B,C)=\\mathcal J(C,-B,A)$), so when $A$ is the largest set the condition reads $C-B\\subset A$. This does not matter for its use in Props 4.6/4.7, where the third set is the largest. The normalisation of $\\mathcal E$ ($|\\mathcal E|=\\omega_d$) is implicit."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[],
 passes=dict(restate="Burchard's equality characterisation for J(1_A,1_B,1_C).",attack="balls themselves: equality; c=a+b consistent with J(a+A*,b+B*,a+b+C*)=J(A*,B*,C*).",
  proof_steps="citation",hypothesis_ledger="finite positive measure sets.",cross_statement="Prop 4.6 says alpha,beta,gamma are 'in increasing order', which Thm 3.1 does not say; harmless."),
 alternate_readings=["permutation without reflection: slightly wrong in the degenerate case when A or B is largest; with reflection: correct"],
 prover_hint="unclear",prover_note="Citation of Burchard; not formalisable in Mathlib.",new_claim_suggested=None))
R.append(dict(claim_id="C22",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.88,severity=None,category=None,defect_location=None,exact_quote=None,
 evidence=("$\\int_D A(x,n,D)dx=\\int\\prod_{l=0}^n1_D(x+\\sum_{k\\le l}x_k)\\prod_i j(x_i)$ over $(\\mathbb R^d)^{n+1}$ is correct ($P_x$ starts at $x$, $S_l=x+\\sum_{k\\le l}J_k$). This is (3.4) with $k=n+1$ variables and $m=2n+1$ nonnegative functions ($n+1$ copies of $1_D$, $n$ of $j$), so $k\\le m$, and all level sets have finite measure. Rearranging gives $1_{D^*}$ and $j^*$, and the result equals $\\int_{D^*}A^*(x,n,D^*)dx$ by the same unfolding with $J^*_i\\sim j^*$. "
  "'$\\mathbb R$', '$(\\mathbb R)^n$', '$\\mathbb R^{n+1}$' should be $\\mathbb R^d$, $(\\mathbb R^d)^n$, $(\\mathbb R^d)^{n+1}$: typo only."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[],
 passes=dict(restate="int_D A(x,n,D) <= int_{D*} A*(x,n,D*).",attack="n=1: reduces to the Riesz form of C03; n=0: |D|=|D*|.",proof_steps="unfold: OK; BLL: OK; refold: OK.",
  hypothesis_ledger="j>=0 integrable; D of finite measure.",cross_statement="Consistent with [1, Cor 5.5] as used in Prop 4.6."),
 alternate_readings=[],prover_hint="prove",prover_note="Direct BLL application; the n=1 case is Riesz.",new_claim_suggested=None))
for r_ in R:
    q=r_["exact_quote"]
    if q is not None: assert q in paper, r_["claim_id"]
json.dump({"reviews":R},open(r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0045-On_the_principal_eigenvalue_for_compound_Poisson_processes\math-audit-v5-bal\audit\adversary_C.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
print("ok")
