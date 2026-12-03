import json, os
AUD = r'C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0045-On_the_principal_eigenvalue_for_compound_Poisson_processes\math-audit-v5-bal'
paper = open(r'C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0045-On_the_principal_eigenvalue_for_compound_Poisson_processes\paper.md', encoding='utf-8').read()
q14 = r"= \frac{1}{|D|} \int_D \mathbb{P}_x(J_1 \in D) dx = \frac{1}{|D|} \int_D \int_D j(x+u) du\, dx."
assert q14 in paper


def R(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=[], alternate_readings=[], new_claim_suggested=None)
    base.update(k)
    return base


rev = []
rev.append(R(
    claim_id="C14", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.93, severity="minor",
    category="Counterexample",
    defect_location="Lemma 4.5, second equality of the displayed statement (l. 235)", exact_quote=q14,
    evidence=(
        "With $\\mathbb{P}_x(J_1\\in D)=\\mathbb{P}(x+J_1\\in D)=\\int_D j(u-x)\\,du$ (the reading forced by $\\alpha$ at l. 267 "
        "and by Theorem 2.1, $\\lambda_1=r(1-\\alpha)$ with $\\alpha=\\frac1{|D|}\\int_D\\int_D j(y-x)dydx$), the middle term is "
        "$\\frac1{|D|}\\int_D\\int_D j(u-x)\\,du\\,dx$. Symmetry of $j$ gives $j(u-x)=j(x-u)$, not $j(x+u)$; the two double integrals "
        "agree only when e.g. $D=-D$. Exact check, $d=1$, $D=(0,1)$, $j=\\frac1{2h}1_{(-h,h)}$ (symmetric pdf, Condition 4.1 item 1):\n\n"
        "```\nh= 1/10  LHS (j(u-x)) = 19/20   RHS (j(x+u)) = 1/40\nh= 1/2   LHS (j(u-x)) = 3/4     RHS (j(x+u)) = 1/8\n"
        "Gaussian sd=0.1: LHS ~ 0.918  RHS ~ 0.0396 ;  D=(-1/2,1/2): both ~0.92\n```\n\n"
        "Severity minor: a slip in the identity; the proof of Thm 2.1 uses $\\alpha$ in the $\\mathbb P_z$ form, not the $j(x+u)$ form. "
        "**Routed to C13/C15/C01 (not this identity):** the *limit* asserted in Lemma 4.5 is itself false in general. The conditional "
        "survival ratio converges to the spectral radius $\\rho$ of $Kf(x)=\\int_D j(y-x)f(y)dy$ on $L^2(D)$ (quasi-stationary limit), and "
        "$\\alpha=\\langle 1,K1\\rangle/|D|\\le\\rho$ (Rayleigh quotient) with strict inequality unless $K1$ is constant on $D$. "
        "checks/C14_alpha_vs_rho.py, $D=(0,1)$, $h=0.1$: `alpha=0.95053  rho=0.98602  limiting survival ratio=0.98602`. The proof (l. 249) "
        "applies Lemma 4.4, which conditions only on $\\{S_n\\in D\\}$, to the law of $S_n$ conditioned on the whole path "
        "$\\bigcap_{k\\le n}\\{S_k\\in D\\}$; that law is not asymptotically uniform. Theorem 2.1's $r(1-\\alpha)$ should be $r(1-\\rho)$."),
    counterexample="d=1, D=(0,1), j=5*1_{(-0.1,0.1)}: (1/|D|) int_D P_x(J_1 in D) dx = 19/20 but (1/|D|) int_D int_D j(x+u) du dx = 1/40.",
    checks=["checks/C14_identity.py", "checks/C14_alpha_vs_rho.py"],
    passes={
        "restate": "For symmetric pdf j and bounded open D, (1/|D|) int_D P_x(J_1 in D)dx = (1/|D|) int_D int_D j(x+u)du dx (the limit itself is C13).",
        "attack": "Non-symmetric D=(0,1), narrow symmetric j: 19/20 vs 1/40. Holds when D=-D.",
        "proof_steps": "No proof given; identity asserted. WRONG: j(x+u) should be j(u-x).",
        "hypothesis_ledger": "Condition 4.1(1) (symmetric j) is the only relevant hypothesis; the identity would need D=-D, which is not assumed.",
        "cross_statement": "Inconsistent with Thm 2.1 (l. 31), which uses j(y-x). The Lemma 4.5 limit contradicts the spectral theory of K (routes to C13, C15, C01)."},
    alternate_readings=[
        "P_x(J_1 in D)=P(x+J_1 in D) (adopted): the identity fails.",
        "Literal P_x(J_1 in D)=P(J_1 in D)=int_D j: LHS = int_D j(u)du, still != RHS (D=(0,1), h=0.1: 1/2 vs 1/40)."],
    prover_hint="refute",
    prover_note="d=1, D=(0,1), j uniform on (-1/10,1/10): both double integrals are polygon areas times 5, 19/20 != 1/40."))

rev.append(R(
    claim_id="C18", confidence=0.92,
    evidence=(
        "$\\sum_{n\\ge N}e^{-rt}\\frac{(rt)^n}{n!}\\beta^{n-N+1}=e^{-rt}\\beta^{-N+1}\\sum_{n\\ge N}\\frac{(rt\\beta)^n}{n!}\\le\\beta^{-N+1}e^{rt(\\beta-1)}$ "
        "for $\\beta=\\alpha+\\varepsilon>0$. The first line uses $A\\le1$ for $n<N$ and C17's bound for $n\\ge N$, integrated over $D$ (factor $|D|$). "
        "mpmath (40 digits) on 4 parameter sets, including $\\beta>1$ and small $t$: the upper bound is always at least the tail "
        "(e.g. r=2,t=5,beta=0.7,N=4: tail 0.13328, bound 0.14515)."),
    checks=["checks/C18_C20_series.py"],
    passes={
        "restate": "Q <= |D|(sum_{n<N} e^{-rt}(rt)^n/n! + beta^{-N+1} e^{rt(beta-1)}), beta=alpha+eps.",
        "attack": "beta>1, N=1, small t: holds.",
        "proof_steps": "line 1 (A<=1, C17) OK; line 2 (extend the tail to the full exponential series) OK.",
        "hypothesis_ledger": "beta>0 is needed for beta^{-N+1}; holds since eps>0 and alpha>0.",
        "cross_statement": "Valid conditionally on (4.1)/C17, which rest on Lemma 4.5 (false in general, see C14). The defect is upstream, not in this step."},
    prover_hint="prove",
    prover_note="Factor out beta^{-N+1}; bound the tail of the exponential series by the full series (nonnegative terms)."))

rev.append(R(
    claim_id="C19", confidence=0.9,
    evidence=(
        "Since $\\beta-1>-1$, $e^{rt(\\beta-1)}$ dominates $\\mathrm{poly}(t)e^{-rt}$, so $\\frac1t\\log(\\text{bound})\\to r(\\beta-1)=-r(1-\\alpha)+r\\varepsilon$. "
        "Numerics (r=1, beta=0.3, N=5): t=10,100,1000 give -0.195, -0.652, -0.695, tending to -0.7. Letting eps tend to 0 within (0,alpha) "
        "gives limsup <= -r(1-alpha). Q>0 is needed for the log; it holds since $Q(t)\\ge|D|e^{-rt}>0$ (the n=0 term)."),
    checks=["checks/C18_C20_series.py"],
    passes={
        "restate": "limsup log Q/t <= -r(1-alpha)+r eps, hence <= -r(1-alpha).",
        "attack": "beta>=1: the bound is >= |D| and log/t still tends to r(beta-1) >= 0. Correct.",
        "proof_steps": "take log OK; asymptotic domination OK; eps arbitrary OK (restricted to (0,alpha), still tends to 0).",
        "hypothesis_ledger": "alpha>0 is implicit (eps<alpha); this is a theorem-level assumption.",
        "cross_statement": "Conditional on (4.1); upstream Lemma 4.5 is false in general."},
    prover_hint="prove",
    prover_note="log(a+b) <= log 2 + max(log a, log b); poly(t) e^{-rt} <= e^{rt(beta-1)} eventually."))

rev.append(R(
    claim_id="C20", confidence=0.9,
    evidence=(
        "First line: drop the $n<N$ terms (nonnegative) and use $A(x,n,D)\\ge A(x,N-1,D)(\\alpha-\\varepsilon)^{n-N+1}$ (the product over "
        "$k=N..n$ has $n-N+1$ factors). The second line is in fact an equality: "
        "$\\sum_{n\\ge N}\\frac{(rt)^n}{n!}\\beta^{n-N+1}=\\beta^{-N+1}(e^{rt\\beta}-\\sum_{n<N}\\frac{(rt\\beta)^n}{n!})$. "
        "mpmath: lb - tail = 0 to 40 digits on all test sets."),
    checks=["checks/C18_C20_series.py"],
    passes={
        "restate": "sum_{n>=N} e^{-rt}(rt)^n/n! c0 beta^{n-N+1} >= (indeed =) e^{-rt} beta^{-N+1}(e^{rt beta} - sum_{n<N}(rt beta)^n/n!) c0.",
        "attack": "Boundary N=1, small t, small beta: equality.",
        "proof_steps": "drop terms OK; lower bound from (4.1) OK; series identity OK.",
        "hypothesis_ledger": "beta=alpha-eps>0 is used for beta^{-N+1}; eps<alpha is stated.",
        "cross_statement": "Conditional on (4.1) holding for all x in D and n>=N (C16); upstream Lemma 4.5 issue."},
    prover_hint="prove",
    prover_note="Tail identity of the exponential series; nonnegativity of the omitted terms."))

rev.append(R(
    claim_id="C21", confidence=0.82,
    evidence=(
        "The text at l. 326-361 is scrambled (OCR order), but the logic reconstructs. From C20, for $0<c<\\beta^{-N+1}c_0$ "
        "($c_0=\\int_D A(x,N-1,D)dx$) and large t, $e^{rt\\beta}-\\mathrm{poly}(t)\\ge (c/(\\beta^{-N+1}c_0))e^{rt\\beta}$, so "
        "$Q\\ge c e^{-rt(1-\\alpha+\\varepsilon)}$, hence liminf >= -r(1-alpha)-r eps; then let eps tend to 0. This requires c>0, i.e. c0>0. "
        "The conditional probabilities in (4.1) are defined only when A(x,N-1,D)>0, and (4.1) is asserted for every x in D, so c0>0 "
        "implicitly. This is a fillable GAP."),
    passes={
        "restate": "Q(t) >= c e^{-rt(1-alpha+eps)} eventually with c>0, so liminf log Q/t >= -r(1-alpha).",
        "attack": "c0=0 would break it; it is excluded implicitly by the well-definedness of (4.1).",
        "proof_steps": "choose c OK; eventual bound OK; log OK; eps->0 OK; c>0 GAP (implicit).",
        "hypothesis_ledger": "alpha>eps, N fixed, c0>0 (implicit).",
        "cross_statement": "Conditional on (4.1). Upstream Lemma 4.5 is false in general (see C14): the true limit is -r(1-rho) with rho>alpha."},
    prover_hint="prove",
    prover_note="log Q/t >= log c / t - r(1-alpha+eps); assume c>0."))

rev.append(R(
    claim_id="C06", confidence=0.78,
    evidence=(
        "Under the stated assumptions (discrete spectrum, ONB $\\{\\varphi_n\\}$, existence of $p_D$), "
        "$Q_D(t)=\\langle P_t^D1,1\\rangle=\\sum_n e^{-t\\lambda_n}\\langle 1,\\varphi_n\\rangle^2$ by Parseval; the series converges "
        "since $\\sum\\langle1,\\varphi_n\\rangle^2=|D|$. Correct. Notes for the formaliser and orchestrator: (i) a compound Poisson "
        "process never has a transition density (atom $\\mathbb P_x(X_t=x)\\ge e^{-rt}$), so the hypothesis 'Y admits a transition "
        "density' fails for the X to which the paper later applies (3.1)/(3.2) (l. 267). The final identity still holds via the "
        "spectral theorem for $P_t^D=e^{-rt}e^{rtK}$ when K is compact self-adjoint, so this is not load-bearing. (ii) l. 85 writes "
        "$\\mathcal L\\varphi_n=\\lambda_n\\varphi_n$; with $P_t\\varphi_n=e^{-t\\lambda_n}\\varphi_n$ it should be $-\\lambda_n$ "
        "(outside these lines; a sign typo). (iii) For compound Poisson the eigenvalues accumulate at r, so 'discrete spectrum' must "
        "be read as 'pure point spectrum with an ONB of eigenfunctions'."),
    passes={
        "restate": "Q(t) = sum e^{-t lambda_n} (int_D phi_n)^2 under an ONB of eigenfunctions.",
        "attack": "Compound Poisson: no density exists, but the identity survives via the spectral theorem.",
        "proof_steps": "P_x(tau>t)=P_t^D 1(x) OK; int int p_D OK under the hypothesis; Parseval OK.",
        "hypothesis_ledger": "The transition-density hypothesis fails for X (cross-statement note) but is not needed for the final identity.",
        "cross_statement": "Applied to X in Thm 2.1 outside its literal hypothesis; harmless."},
    alternate_readings=[
        "'discrete spectrum' = lambda_n -> infinity (false for compound Poisson) vs pure point spectrum with an ONB (adopted)."],
    prover_hint="prove",
    prover_note="Parseval for P_t^D 1 in the eigenbasis."))

rev.append(R(
    claim_id="C07", confidence=0.85,
    evidence=(
        "From (3.1), $e^{t\\lambda_1}Q(t)=\\sum_n e^{-t(\\lambda_n-\\lambda_1)}c_n^2\\in[\\sum_{\\lambda_n=\\lambda_1}c_n^2,\\ |D|]$. "
        "The lower end is positive. $P_t^D$ is positivity preserving, so the $\\lambda_1$-eigenspace contains a nonnegative nonzero "
        "function $\\psi$ (|phi| is also a minimiser of the Dirichlet form), and $\\langle1,\\psi\\rangle>0$, so "
        "$\\|\\mathrm{Proj}_{\\lambda_1}1\\|^2>0$. Hence $\\frac1t\\ln Q\\to-\\lambda_1$, with no spectral gap needed. The lead "
        "'needs int phi_1 != 0' is handled by this positivity argument, even if the ONB element phi_1 itself has zero mean."),
    passes={
        "restate": "lambda_1 = -lim ln Q(t)/t.",
        "attack": "Degenerate eigenspace with int phi_1 = 0: the other eigenspace elements compensate.",
        "proof_steps": "leading term OK; positivity of the eigenspace projection GAP (standard).",
        "hypothesis_ledger": "Needs (3.1) and positivity preservation (true for a killed Markov semigroup).",
        "cross_statement": "Used in Thm 2.1 for X; fine given the C06 note."},
    prover_hint="prove",
    prover_note="Sandwich e^{t lambda_1} Q(t) between ||Proj_{lambda_1} 1||^2 > 0 and |D|."))

rev.append(R(
    claim_id="C08", confidence=0.93,
    evidence=(
        "Paths of X are piecewise constant, taking the values $x,S_1,\\dots,S_{N_t}$ on [0,t] (with $S_k$ under $\\mathbb P_x$ meaning "
        "$x+J_1+\\dots+J_k$). For $x\\in D$, $\\{\\tau_D>t,N_t=n\\}=\\{\\bigcap_{k\\le n}S_k\\in D,N_t=n\\}$. Independence of N and "
        "$(J_i)$ factorises this to $A(x,n,D)e^{-rt}(rt)^n/n!$, and the sum/integral interchange is by Tonelli. Correct."),
    passes={
        "restate": "(3.3) as stated.",
        "attack": "n=0: A=1 and the term is e^{-rt}|D|, correct. Boundary tau=t occurs only if X_t is not in D, by right-continuity.",
        "proof_steps": "all OK",
        "hypothesis_ledger": "D open and bounded; independence used.",
        "cross_statement": "Consistent with its uses at l. 262, 397, 452."},
    prover_hint="prove",
    prover_note="Condition on N_t=n; event identity for piecewise-constant paths; Tonelli."))

out = os.path.join(AUD, 'audit', 'adversary_B.json')
json.dump({"reviews": rev}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(rev), out)
