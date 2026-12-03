import json, os
AD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = open(os.path.join(os.path.dirname(AD), 'paper.md'), encoding='utf-8').read()
num = ("Script `checks/C01_eigenvalue_vs_alpha.py` (d=1, D=(0,L), j = N(0,1) density, r=1, Gauss-Legendre Nystrom, 400 nodes):\n"
"```\nL=3.0: alpha=0.734293  mu1=0.754040  r(1-alpha)=0.265707  r(1-mu1)=0.245960\n"
"   K1 on D ranges over [0.4987, 0.8664]\n"
"   P_x(S_(n+1) in D | path in D), x=L/2, n=1,5,20,60: 0.866379 0.754065 0.754040 0.754040\n"
"L=3.0 t=200.0: -logQ/t = 0.240617   (= r(1-mu1) - log(c_1^2)/t)\n"
"L=6.0: alpha=0.867019  mu1=0.908485 ; conditional prob -> 0.908485\n"
"L=1.0: alpha=0.368746  mu1=0.369171\n```\n")
analytic = ("Exact argument: with $K f(x)=\\int_D j(y-x)f(y)\\,dy$ on $L^2(D)$ (compact, self-adjoint since $j$ is symmetric, positive kernel), "
"$\\int_D A(x,n,D)dx=\\langle K^n 1_D,1_D\\rangle$, so by (3.3) $Q_D^X(t)=e^{-rt}\\langle e^{rtK}1_D,1_D\\rangle=\\sum_n e^{-rt(1-\\mu_n)}\\langle 1_D,\\psi_n\\rangle^2$ "
"with $\\langle 1_D,\\psi_1\\rangle>0$ (Krein-Rutman / positivity of $\\psi_1$). Hence $-\\lim_t \\log Q_D^X(t)/t=r(1-\\mu_1)$, $\\mu_1=\\sup_f \\langle Kf,f\\rangle/\\|f\\|^2$. "
"The paper's $\\alpha=\\langle K1_D,1_D\\rangle/|D|$ is the Rayleigh quotient at $f=1_D$, so $\\mu_1\\ge\\alpha$ with equality iff $K1_D=\\alpha 1_D$ a.e. on $D$, i.e. iff $x\\mapsto\\int_D j(y-x)dy$ is a.e. constant on $D$. "
"For a Gaussian $j$ and an interval $D$, $K1_D(x)=\\Phi(L-x)-\\Phi(-x)$ is not constant, so $\\mu_1>\\alpha$ strictly and $\\lambda_1^X(D)=r(1-\\mu_1)<r(1-\\alpha)=\\frac{r}{|D|}\\int_D\\int_{D^c}j(y-x)dydx$. ")
ce = {"d": 1, "D": "(0,3)", "j": "standard normal density", "r": 1, "alpha": 0.734293, "mu_1": 0.754040,
      "paper_value_r(1-alpha)": 0.265707, "true_value_r(1-mu_1)": 0.245960}
R = []
R.append(dict(claim_id="C01", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.95, severity="critical",
 category="Counterexample", defect_location="Theorem 2.1 statement (l. 31); root cause in Lemma 4.5 / its proof (l. 234-253) and (4.1) (l. 276)",
 exact_quote="λ_1^X(D) = (r / |D|) ∫_D ∫_{D^c} j(y − x) dy dx.",
 evidence=analytic + "\n\n" + num + "\nThe formula equals $r(1-\\alpha)$, the Rayleigh quotient of $-\\mathcal L$ at $1_D$, i.e. only an upper bound for $\\lambda_1$. It is exact only in the degenerate case where $\\int_D j(y-x)dy$ is constant on $D$ (e.g. uniform jumps with $D-D\\subset A$).",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=ce, checks=["checks/C01_eigenvalue_vs_alpha.py"],
 passes={"restate": "For symmetric pdf j (Cond. 4.1, plus the Lemma 4.3 moment/integrability conditions) and bounded open D: lambda_1^X(D) = -lim log Q_D^X(t)/t = r(1-alpha), alpha=(1/|D|) int_D int_D j(y-x).",
  "attack": "Spectral computation: Q(t)=e^{-rt}<e^{rtK}1,1>, so the limit is r(1-mu_1), mu_1 = top eigenvalue of K >= alpha, strict unless K1_D is constant on D. Gaussian j on D=(0,3): 0.2460 vs paper's 0.2657.",
  "proof_steps": "(3.3) OK | reduction to lim log Q/t OK | (4.1) from Lemma 4.5 WRONG (limit is mu_1 not alpha) | product bound OK given (4.1) | series bounds OK | conclusion collapses",
  "hypothesis_ledger": "Condition 4.1 item 2 missing in text; Lemma 4.3 hypotheses (finite variance, |phi|^k integrable) not in printed Cond. 4.1 - irrelevant to the counterexample, which satisfies all of them. Discrete-spectrum assumption (l.85) does not hold for compound Poisson (essential spectrum at r), but the (3.2)-based value is r(1-mu_1) regardless.",
  "cross_statement": "Lemma 4.4 (conditioning on {S_n in D}) is used in Lemma 4.5 where conditioning is on the whole path; this mismatch is the source. Lemma 4.5's last expression j(x+u) also differs from alpha's j(y-x) (C14)."},
 alternate_readings=["lambda_1 as bottom of the spectrum of -L: equals r(1-mu_1), still fails", "lambda_1 via (3.2): equals r(1-mu_1), still fails"],
 prover_hint="refute", prover_note="Refute via Rayleigh: mu_1 > alpha whenever x -> int_D j(y-x)dy is non-constant on D (Gaussian j, D=(0,3)); Q(t)=e^{-rt}<e^{rtK}1,1>.",
 new_claim_suggested=None))
R.append(dict(claim_id="C11", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.7, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Statement: for fixed $x$, the law of $x+S_n$ given $x+S_n\\in D$ converges weakly to Unif(D), uniformly in $x\\in E$ ($E$ undefined; l. 249 suggests $E=D$; any bounded $E$ works). True under the Lemma 4.3 hypotheses: $j_n\\to\\gamma$ uniformly and $\\gamma$ is continuous at 0, so $\\sup_{v\\in D-x}|j_n(v/\\sigma\\sqrt n)-\\gamma(0)|\\le\\|j_n-\\gamma\\|_\\infty+\\sup_{|u|\\le R/\\sigma\\sqrt n}|\\gamma(u)-\\gamma(0)|\\to0$ uniformly for $x$ in a bounded set; denominators $\\to|D|\\gamma(0)>0$. Gaps: (i) finite variance and $|\\phi|^k\\in L^1$ are needed (Lemma 4.3) but printed Condition 4.1 has only item 1; item (2), referenced at l. 170, is missing from the text, presumably these conditions; (ii) proof step l. 214 ($D-x\\subset D-D$) is wrong for $x\\notin D$ (reported on C12), repairable; (iii) d>1 anisotropic covariance: limit density is $N(0,\\Sigma/\\sigma^2)$ not $\\gamma$, but only its value at 0 matters; (iv) typo dv for dw at l. 228. This lemma is TRUE but it is not what Lemma 4.5 needs (see C15).",
 missing_hypothesis=None, stated_elsewhere="Condition 4.1 item (2) referenced at l. 170 but absent from the text", counterexample=None, checks=["checks/C12_sup_D_minus_x.py"],
 passes={"restate": "For every x in R^d and xi: E_x[e^{i xi S_n} | S_n in D] -> |D|^{-1} int_D e^{i xi w} dw; uniformly on E.",
  "attack": "x far from D (holds, by continuity of gamma at 0); d>1 anisotropic (holds); infinite variance not covered by the proof.",
  "proof_steps": "change of variables l.196-202 OK | l.212 missing modulus on exponential, harmless | l.213 OK | l.214 WRONG for x not in D (minor, C12) | limit via Lemma 4.3 OK | ratio limit OK",
  "hypothesis_ledger": "Needs Var<inf and |phi|^k integrable (Lemma 4.3), not in printed Cond. 4.1; mean zero from symmetry.",
  "cross_statement": "Used by Lemma 4.5 for a different conditioning event; the defect is there, not here."},
 alternate_readings=["E = D (from l. 249)", "E arbitrary bounded set"],
 prover_hint="prove", prover_note="Local CLT (uniform density convergence) + continuity of gamma at 0; no local CLT in Mathlib.",
 new_claim_suggested=None))
R.append(dict(claim_id="C12", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="minor", category="Invalid inference",
 defect_location="proof of Lemma 4.4, display l. 213-214",
 exact_quote=r"&\leq |D| \sup_{v \in D-D} \left| j_n\left(\frac{v}{\sigma\sqrt{n}}\right) - \gamma(0) \right| ,",
 evidence="The step $\\sup_{v\\in D-x}\\le\\sup_{v\\in D-D}$ needs $D-x\\subset D-D$, i.e. $x\\in D$, but Lemma 4.4 is stated for any $x\\in\\mathbb R^d$. Script `checks/C12_sup_D_minus_x.py` (J~N(0,1), so $j_n=\\gamma$; D=(0,1), x=5, xi=0):\n```\nx=5.0 n=1: LHS=3.989e-01  sup_(D-D)=1.570e-01  l.214 holds? False\nx=5.0 n=100: LHS=3.854e-02  sup_(D-D)=1.990e-03  l.214 holds? False\nx=5.0 n=10000: LHS=4.054e-04  sup_(D-D)=1.995e-05  l.214 holds? False\nx=0.5 (in D): holds for all n\n```\nThe chain's final bound is false for every n at x=5. Repair: bound by $\\|j_n-\\gamma\\|_\\infty+\\sup_{|u|\\le \\mathrm{diam}(D-x)/\\sigma\\sqrt n}|\\gamma(u)-\\gamma(0)|$, which still tends to 0 (uniformly for x in a bounded set). Line 212 also drops the modulus of $e^{i\\xi\\cdot(x+v)}$ (harmless). The limit claimed at l. 218-222 is correct.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample={"x": 5, "D": "(0,1)", "j": "N(0,1)", "xi": 0, "n": "any"}, checks=["checks/C12_sup_D_minus_x.py"],
 passes={"restate": "|num - gamma(0) int_D e^{i xi w}dw| <= |D| sup_{D-D}|j_n(v/sigma sqrt n)-gamma(0)| -> 0.",
  "attack": "x outside D breaks D-x subset D-D; verified numerically.",
  "proof_steps": "l.211->212 OK (modulus typo) | 212->213 OK | 213->214 WRONG unless x in D | ->0 via Lemma 4.3 OK",
  "hypothesis_ledger": "implicit x in D used; lemma claims all x.", "cross_statement": "Theorem 2.1 only needs x in D, so no downstream damage."},
 alternate_readings=["If read only for x in D (or E=D), the step is OK"],
 prover_hint="prove", prover_note="True for x in D; for general x take the sup over D-x and use continuity of gamma at 0.",
 new_claim_suggested=None))
R.append(dict(claim_id="C13", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.95, severity="critical", category="Counterexample",
 defect_location="Lemma 4.5 statement (l. 234-235) and its proof (l. 249-253)",
 exact_quote=r"= \frac{1}{|D|} \int_D \mathbb{P}_x(J_1 \in D) dx = \frac{1}{|D|} \int_D \int_D j(x+u) du\, dx.",
 evidence="$\\mathbb P_x(S_{n+1}\\in D\\mid S_1,\\dots,S_n\\in D)=(K^{n+1}1_D)(x)/(K^n1_D)(x)\\to\\mu_1$ (power iteration: $K$ compact self-adjoint with positive kernel, $\\psi_1>0$, spectral gap), the top eigenvalue of $K$, not $\\alpha$. The law of $S_n$ given survival of the whole path converges to the quasi-stationary law $\\propto\\psi_1$, not to the uniform law. " + num + "\nWith x=L/2 the ratio stabilises at 0.754040 = mu_1 while alpha=0.734293. The second equality is also wrong as printed: $\\int_D\\int_D j(x+u)$ differs from $\\int_D\\int_D j(u-x)$ for symmetric $j$ (C14).",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=ce, checks=["checks/C01_eigenvalue_vs_alpha.py"],
 passes={"restate": "lim_n P_x(S_{n+1} in D | S_1,...,S_n in D) = alpha, uniformly in x in E.",
  "attack": "Explicit Gaussian computation: limit mu_1=0.75404 vs alpha=0.73429.",
  "proof_steps": "Markov step l.242-246 OK | 'Lemma 4.4 gives uniform limit of S_n given path survival' WRONG (Lemma 4.4 conditions only on S_n in D) | bounded convergence/cancellation then gives the wrong limit",
  "hypothesis_ledger": "All hypotheses satisfied by the counterexample.",
  "cross_statement": "Misapplies Lemma 4.4 (different conditioning event); limit expression j(x+u) inconsistent with alpha at l.267."},
 alternate_readings=["Uniform-in-x or pointwise reading: both false"],
 prover_hint="refute", prover_note="Witness d=1, D=(0,3), j=N(0,1): ratio -> mu_1(K) > alpha by the Rayleigh equality case.",
 new_claim_suggested=None))
R.append(dict(claim_id="C15", outcome="PROOF_DEFECT", error_detected=True, confidence=0.92, severity="critical", category="Misapplied result",
 defect_location="proof of Lemma 4.5, l. 249-253",
 exact_quote=r"From Lemma 4.4 the distribution of \( S_n \), conditioned on \( S_n \in D \), converges weakly to the uniform distribution on \( E \).",
 evidence="The numerator at l. 246 is $\\mathbb E_x[g(S_n);\\bigcap_{k\\le n}\\{S_k\\in D\\}]$ with $g(z)=\\mathbb P(z+J\\in D)$, so the proof needs the law of $S_n$ conditioned on the whole-path event $\\bigcap_{k=1}^n\\{S_k\\in D\\}$. Lemma 4.4 only concerns conditioning on $\\{S_n\\in D\\}$. These differ: the path-conditioned law has density $\\propto K^n1_D$ (times the starting kernel) and converges to $\\psi_1/\\int\\psi_1$ (quasi-stationary), so the ratio tends to $\\langle K\\psi_1,1_D\\rangle/\\langle\\psi_1,1_D\\rangle=\\mu_1$, not $\\alpha$. The text asserts 'as it is conditioned on the event $S_n\\in D$ in the numerator' but the numerator conditions on the full path. The display '$\\lim_n\\mathbb P_{S_n}(J_{n+1}\\in D)=\\dots$' is also ill-formed (a random quantity). Numerics (C01 script): ratio -> 0.754040 vs alpha 0.734293.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=ce, checks=["checks/C01_eigenvalue_vs_alpha.py"],
 passes={"restate": "E_x[g(S_n) | S_1..S_n in D] -> (1/|D|) int_D g, deduced from Lemma 4.4.",
  "attack": "Gaussian example contradicts it.", "proof_steps": "use of Lemma 4.4 WRONG (wrong conditioning event)",
  "hypothesis_ledger": "n/a", "cross_statement": "Lemma 4.4's event {S_n in D} vs the path event: the inter-statement defect."},
 alternate_readings=[], prover_hint="refute", prover_note="Path-conditioned law of S_n -> normalised psi_1; limit is mu_1.", new_claim_suggested=None))
R.append(dict(claim_id="C16", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.92, severity="critical", category="Counterexample",
 defect_location="proof of Theorem 2.1, (4.1) (l. 273-279)",
 exact_quote=r"\alpha - \varepsilon < \mathbb{P}_x \left( S_n \in D \mid \bigcap_{k=1}^{n-1} \{ S_k \in D \} \right) < \alpha + \varepsilon \tag{4.1}",
 evidence="Since the conditional probability converges to $\\mu_1$ (C13), for any $\\varepsilon<\\mu_1-\\alpha$ the upper half of (4.1) fails for all large n. Gaussian j, D=(0,3): the conditional probability at x=1.5 equals 0.754040 for n>=20 while alpha+eps < 0.754 for eps < 0.0197 (e.g. eps=0.01: 0.7443). Also Lemma 4.5 asserts uniformity only on the undefined set E, whereas (4.1) is used uniformly in x in D (minor; fine if E=D).",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=dict(ce, eps=0.01, x=1.5), checks=["checks/C01_eigenvalue_vs_alpha.py"],
 passes={"restate": "forall eps in (0,alpha) exists N, forall n>=N, x in D: alpha-eps < P_x(S_n in D | S_1..S_{n-1} in D) < alpha+eps.",
  "attack": "Fails with eps=0.01 in the Gaussian example.", "proof_steps": "inherits Lemma 4.5 (WRONG)", "hypothesis_ledger": "uniformity on D vs E",
  "cross_statement": "Relies on the false Lemma 4.5."},
 alternate_readings=["With mu_1 in place of alpha the bracket is plausible (uniform convergence of K^{n+1}1/K^n1 on D needs a positivity argument near the boundary)"],
 prover_hint="refute", prover_note="Witness Gaussian j on (0,3), eps=0.01: conditional probability -> 0.75404 > alpha+eps=0.7443.", new_claim_suggested=None))
R.append(dict(claim_id="C17", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None, defect_location=None, exact_quote=None,
 evidence="Chain rule: $A(x,n,D)=\\mathbb P_x(\\cap_{k<N})\\prod_{k=N}^n\\mathbb P_x(S_k\\in D\\mid\\cap_{j<k})$ is the telescoping identity (valid when the conditioning events have positive probability; if one has probability 0 then $A=0$ and the bound is trivial). Dropping the first factor ($\\le1$) and applying the upper half of (4.1) to the $n-N+1$ factors gives $(\\alpha+\\varepsilon)^{n-N+1}$. The inference is valid; its premise (4.1) is false (C16), so $A\\le(\\alpha+\\varepsilon)^{n-N+1}$ is false as an unconditional statement ($A$ behaves like $c\\,\\mu_1^n$).",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes={"restate": "Given (4.1) for k>=N, A(x,n,D) <= (alpha+eps)^{n-N+1}.", "attack": "Exponent count n-N+1 correct; zero-probability conditioning harmless.",
  "proof_steps": "chain rule OK | drop factor OK | bound OK", "hypothesis_ledger": "uses only the upper half of (4.1)", "cross_statement": "Premise C16 is false."},
 alternate_readings=["Conditional on (4.1): true", "Unconditional: false (inherits C16)"],
 prover_hint="prove", prover_note="As an implication from (4.1): telescoping product of probabilities, each <=1 or <=alpha+eps.", new_claim_suggested=None))
R.append(dict(claim_id="C10", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.7, severity=None, category=None, defect_location=None, exact_quote=None,
 evidence="Recalled local CLT. As printed it omits mean zero (Feller XV.5 Thm 2 assumes $E J=0$ and is 1-dimensional); with mean $m\\ne0$ the density of $S_n/(\\sigma\\sqrt n)$ drifts off and $j_n\\to0$ pointwise, so mean zero is necessary. It is supplied by the standing Section 4 assumption (l. 159-161, Condition 4.1: symmetric density, hence mean 0 given finite variance). For d>1, 'Var(J_1)' must be read as the covariance matrix with $\\sqrt{n\\,\\mathrm{Var}}$ its matrix square root (then the multivariate local CLT gives the standard Gaussian limit); under a scalar reading with anisotropic covariance the limit is $N(0,\\Sigma/\\sigma^2)$, not standard, but Lemma 4.4 only uses the value at 0, so nothing downstream breaks. $|\\phi|^k\\in L^1$ is the right hypothesis for uniform density convergence.",
 missing_hypothesis=None, stated_elsewhere="mean zero via symmetry in Condition 4.1 (l. 159-161), standing for Section 4", counterexample=None, checks=[],
 passes={"restate": "iid J_i with density, finite (co)variance, |phi|^k integrable => density of normalised S_n -> standard Gaussian uniformly.",
  "attack": "nonzero mean (excluded by standing symmetry); anisotropic d>1 (fails only under the scalar reading).", "proof_steps": "citation only",
  "hypothesis_ledger": "mean zero implicit; matrix normalisation implicit in d>1", "cross_statement": "Printed Condition 4.1 lacks finite variance / |phi|^k integrability, so Lemma 4.3 is not automatically applicable in Lemmas 4.4-4.5 (item (2) missing)."},
 alternate_readings=["d=1 or matrix normalisation: true", "scalar normalisation in d>1 anisotropic: false"],
 prover_hint="unclear", prover_note="True with mean zero and matrix normalisation (standard local CLT); not in Mathlib.", new_claim_suggested=None))
for r_ in R:
    q = r_["exact_quote"]
    assert q is None or q in P, r_["claim_id"]
json.dump({"reviews": R}, open(os.path.join(AD, 'audit', 'adversary_A.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("ok", len(R))
