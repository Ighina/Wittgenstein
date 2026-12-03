import json, sys, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(os.path.dirname(base), "paper.md"), encoding="utf8").read()
q11 = "hence the total error in the estimate d̃^{(t)}(u, v) is the accumulation of at most t Laplace random variables"
q09 = "max_{u,v ∈ V} |d̃^{(t)}(u, v) - d_G^{(t)}(u, v)| ≤ O(√t · log(n/γ)/ε)"
q15 = "Since each tree has at most n/2 vertices, the maximum recursion depth is bounded by log(n)."
for q in [q11, q09, q15]:
    assert q in paper, q
c09_out = """n=400 t=   4  error>=    16.95  sqrt(t)log(n/g)/eps=  13.37  ratio= 1.27
n=400 t=  16  error>=    87.43  sqrt(t)log(n/g)/eps=  26.74  ratio= 3.27
n=400 t=  64  error>=   361.41  sqrt(t)log(n/g)/eps=  53.48  ratio= 6.76
n=400 t= 128  error>=   728.44  sqrt(t)log(n/g)/eps=  75.63  ratio= 9.63  (t ln n/eps = 766.9)"""
R = []
R.append(dict(claim_id="C09", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="critical",
 category="Counterexample", defect_location="Lemma 3.1 statement (l. 117-118); the defective step is the accuracy argument l. 124 (C11)",
 exact_quote=q09,
 evidence=("Take $G=K_n$ with all true weights $0$ (non-negative, allowed). Then $d_G^{(t)}(u,v)=0$ for every pair with $t\\ge1$. "
  "In $\\tilde G$ each edge gets $\\mathrm{Lap}(1/\\varepsilon)$. A greedy simple path from $u$ to $v$ with $t$ hops picks at each step the most negative of $\\ge n-t$ fresh noisy edges, each $\\approx -\\ln((n-t)/2)/\\varepsilon$. "
  "So $\\tilde d^{(t)}(u,v)\\le -(t-1)\\ln((n-t)/2)/\\varepsilon+O(\\log/\\varepsilon)$ with high probability, and the error is $\\Omega(t\\log n/\\varepsilon)$, not $O(\\sqrt t\\log(n/\\gamma)/\\varepsilon)$. "
  "The ratio grows like $\\sqrt t$, so no constant in the $O(\\cdot)$ works (e.g. $t=n^{1/2}$ gives error $\\Omega(n^{1/2}\\log n)$ against the claimed $n^{1/4}\\log n$). "
  "Script output (median over 20 trials, $\\varepsilon=1$, $\\gamma=0.5$; the error is a lower bound because greedy upper-bounds the noisy minimum):\n```\n" + c09_out + "\n```\n"
  "The ratio grows with $t$ (median error > bound, so the bound fails with probability at least $1/2\\ge\\gamma$). The privacy part (C10) is fine. Only the accuracy bound fails. "
  "The correct input-perturbation bound is $O(t\\log(n/\\gamma)/\\varepsilon)$: union-bound the $|E|$ edge noises and multiply by $t$ hops. "
  "This propagates into the main theorem of Section 3, whose nearly-optimal bound depends on the $\\sqrt t$ factor."),
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="K_n, all weights 0, t ~ sqrt(n): noisy t-hop distance ~ -(t-1) ln(n/2)/eps, error Theta(t log n/eps) >> sqrt(t) log(n/gamma)/eps",
 checks=["checks/C09_tHop_input_perturbation.py"],
 passes=dict(restate="eps-DP algorithm releasing noisy t-hop distances with max_{u,v}|d~^(t)-d^(t)| <= C sqrt(t) log(n/gamma)/eps w.p. 1-gamma, C absolute.",
  attack="All-zero weights on K_n: the minimising noisy path is chosen by the noise, so the error is t times a minimum of Laplace variables. Error Theta(t log n). Verified numerically.",
  proof_steps="privacy (l.120,122) OK; 'error = sum of <= t Laplace vars' WRONG (path is noise-selected; the error is min_P[w(P)+N(P)] - min_P w(P), not N of a fixed path); Lemma 2.4 application WRONG (requires a fixed index set); Prop E.2 OK; union bound over n^2 pairs OK but insufficient (needs a union over all <=t-hop paths)",
  hypothesis_ledger="t, eps, gamma used. Implicit non-negative weights used for the privacy remark only. No hypothesis excludes the counterexample.",
  cross_statement="Lemma 2.4 is stated for a fixed sum of independent Laplace variables. Applied here to a data-dependent selection. The displayed bound in l.126 compares to d_{G~} (the noisy graph itself), a typo for d_G."),
 alternate_readings=["If d~^(t) were the noisy weight of the TRUE shortest t-hop path (a fixed path), the sqrt(t) bound would hold, but that path is not computable privately (it depends on w). Under the paper's algorithm (l.122: shortest t-hop distance in G~) the claim fails.",
  "Walks vs simple paths: with walks and negative noisy weights the error is even larger."],
 prover_hint="refute", prover_note="Witness K_n with zero weights: greedy noisy path gives error >= (t-1)*E[min of n-t Laplace] ~ t ln n/eps; the ratio to sqrt(t) log(n/gamma) is unbounded in t.",
 new_claim_suggested=None))
R.append(dict(claim_id="C10", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.88, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("Releasing $\\tilde w=w+\\mathrm{Lap}(1/\\varepsilon)^{|E|}$ is the Laplace mechanism for the identity map $w\\mapsto w$. Under Def. 2.1 ($\\|w-\\tilde w\\|_1\\le1$) the identity has $\\ell_1$ sensitivity 1, so Lemma 2.3 gives $\\varepsilon$-DP, and t-hop distances are post-processing. "
  "The sentence about shortest-path sensitivity is irrelevant to this conclusion, but it is itself true: any fixed path weight changes by at most $\\|w-\\tilde w\\|_1\\le1$, so the minimum changes by at most 1, whether or not the path is simple. The conclusion is correct."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="Input perturbation with Lap(1/eps) per edge is eps-DP; t-hop distances are post-processing.", attack="Neighbouring graphs differ in l1 <= 1, so the identity has sensitivity 1. No attack succeeds.",
  proof_steps="sensitivity remark OK but irrelevant; Lemma 2.3 to the identity OK; post-processing OK (standard, not stated as a lemma in the paper)", hypothesis_ledger="Def 2.1 neighbouring notion used.", cross_statement="Consistent with Def 2.1/2.2 and Lemma 2.3."),
 alternate_readings=[], prover_hint="prove", prover_note="Laplace mechanism on the identity map with sensitivity 1, plus post-processing.", new_claim_suggested=None))
R.append(dict(claim_id="C11", outcome="PROOF_DEFECT", error_detected=True, confidence=0.9, severity="critical", category="Invalid inference",
 defect_location="proof of Lemma 3.1, accuracy paragraph (l. 124) and the application of Lemma 2.4",
 exact_quote=q11,
 evidence=("The output is $\\tilde d^{(t)}(u,v)=\\min_{P:|P|\\le t}(w(P)+N(P))$, where $N(P)$ is the sum of the Laplace noises on $P$. Hence $N(P^*)\\ge\\tilde d-d\\ge\\min_P N(P)$ (with $P^*$ the true shortest t-hop path) over all $\\le t$-hop paths. "
  "The upper deviation is the noise of one fixed path, so Lemma 2.4 applies and gives $\\sqrt t$. The lower deviation is a minimum over exponentially many paths, chosen by the noise itself. "
  "It is not a fixed sum of $\\le t$ independent Laplace variables, so Lemma 2.4 (a fixed sum $X_1+\\dots+X_t$) does not apply. A union bound over $\\le n^t$ paths would cost $\\log(n^t/\\gamma)$, i.e. $\\sqrt t\\cdot t\\log n$. "
  "Concretely, on $K_n$ with zero weights the error is $\\Theta(t\\log n/\\varepsilon)$. See C09 and checks/C09_tHop_input_perturbation.py: the ratio to $\\sqrt t\\log(n/\\gamma)$ goes 1.27, 3.27, 6.76, 9.63 for $t=4,16,64,128$."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample="K_n with zero weights (see C09)", checks=["checks/C09_tHop_input_perturbation.py"],
 passes=dict(restate="Per pair, w.p. >= 1-gamma/n^2, |d~^(t)(u,v)-d^(t)(u,v)| <= O(sqrt(t) log(n^2/gamma)/eps).", attack="Zero-weight complete graph refutes it.",
  proof_steps="'sum of at most t edge weights' OK; 'error = accumulation of at most t Laplace vars' WRONG (the minimiser is random and noise-dependent); Lemma 2.4 application WRONG (misapplied)",
  hypothesis_ledger="Lemma 2.4 needs a fixed collection of independent Laplace variables. That hypothesis fails here.", cross_statement="Misapplies Lemma 2.4 (C04)."),
 alternate_readings=["One-sided (upper) error d~ - d <= N(P*) is fine with sqrt(t); the two-sided claim fails."],
 prover_hint="refute", prover_note="Same witness as C09; the lower tail is a minimum over noise-selected paths.", new_claim_suggested=None))
R.append(dict(claim_id="C12", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.92, severity=None, category=None, defect_location=None, exact_quote=None,
 evidence=("$\\log(n^2/\\gamma)=2\\log n+\\log(1/\\gamma)\\le2\\log(n/\\gamma)$ since $\\log(1/\\gamma)\\ge0$. This is Prop E.2(1) with $\\lambda=1$, so $C=2$. "
  "Numerically the max ratio is 1.916 over $n\\in[2,2000]$ and $\\gamma\\in\\{0.5,\\dots,10^{-9}\\}$ (checks/C12_C14_logs.py). Typo: the display has $d_{\\tilde G}^{(t)}$ where $d_G^{(t)}$ is meant. The union-bound sentence is fine but inherits the C11 defect."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C12_C14_logs.py"],
 passes=dict(restate="exists C, for n>=2, gamma in (0,1/2]: log(n^2/gamma) <= C log(n/gamma).", attack="Boundary n=2, gamma=1/2: log 8 / log 4 = 1.5.", proof_steps="Prop E.2(1) OK", hypothesis_ledger="n>=2 ensures log(n/gamma)>0 (also gamma<=1/2).", cross_statement="Typo d_{G~} vs d_G in l.126."),
 alternate_readings=[], prover_hint="prove", prover_note="C=2: log(n^2/g) = log n + log(n/g) <= 2 log(n/g) since g <= 1.", new_claim_suggested=None))
R.append(dict(claim_id="C13", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.78, severity=None, category=None, defect_location=None, exact_quote=None,
 evidence=("The statement is Sealfon's Thm 4.1 with $\\log(1/\\gamma)$ replaced by $\\log(n/\\gamma)$ via a union bound over $n$ vertices. It is true. The proof has fixable local defects:\n"
  "(i) Centroid components have at most $n/2$ vertices, not 'fewer than $n/2$' ($n=2$).\n"
  "(ii) $T_0$ can have $\\lceil n/2\\rceil>n/2$ vertices: path $z-a-b$ rooted at $z$ gives $z^*=a$ and $V_0=\\{z,a\\}$. So the recursion depth is $\\lceil\\log_2 n\\rceil$, not $\\log n$. As a result the privacy step (C15) is off by a factor $\\lceil\\log_2 n\\rceil/\\log n$. Repair: use $\\mathrm{Lap}(\\lceil\\log_2 n\\rceil/\\varepsilon)$. Accuracy is unchanged up to constants.\n"
  "(iii) The hop-count induction (C14) omits $u\\in V_0$, but that case adds 0 distances.\n"
  "The accuracy step is valid: the recursion structure depends only on the public topology, so the $\\le2\\log n$ released terms form a fixed set, and Lemma 2.4 gives $(\\log n/\\varepsilon)\\sqrt{2\\log n}\\log(n/\\gamma)$."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C15_centroid_depth.py", "checks/C12_C14_logs.py"],
 passes=dict(restate="For every rooted tree on n vertices, eps in (0,1], gamma in (0,1/2]: an eps-DP release of all d(z,u) with max error <= C log^1.5 n log(n/gamma)/eps w.p. 1-gamma.",
  attack="n=1, 2, 3 and paths: the statement holds (a constant-factor noise fix suffices).",
  proof_steps="centroid fact GAP (fewer vs at most); z* choice OK; T_0 size GAP (ceil(n/2)); per-level sensitivity 1 OK (edge-disjoint released paths); depth log n WRONG-minor (ceil log2 n); composition (C15) minor; hop count (C14) OK base 2; Lemma 2.4 on a fixed set OK; union bound OK",
  hypothesis_ledger="eps<=1, gamma<=1/2 are used only through the O(.) constants; topology public (needed so the recursion structure is data-independent).",
  cross_statement="Lemma 2.1 is stated for integer k; log n is not an integer (minor)."),
 alternate_readings=["log base e: depth log2 n > ln n, so the constant-factor issue worsens, but the result survives with a ceil(log2 n) noise scale."],
 prover_hint="prove", prover_note="Standard centroid recursion with Lap(ceil(log2 n)/eps); accuracy via Laplace concentration on <= 2 ceil(log2 n) fixed terms.", new_claim_suggested=None))
R.append(dict(claim_id="C14", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None, defect_location=None, exact_quote=None,
 evidence=("Recursion $c(1)=0$, $c(n)\\le\\max(c(\\lceil n/2\\rceil),\\,c(\\lfloor n/2\\rfloor)+2)$. The first term is the omitted $V_0$ case. Checked to $n<5000$: no violation of $c(n)\\le2\\log_2 n$. "
  "With natural log it fails from $n=2$ ($c(2)=2>2\\ln2$), and the step $2\\log(n/2)=2\\log n-2$ needs base 2. The paper allows base 2 or $e$ (l. 477), but the identity fixes base 2 here, so this is not a finding. "
  "The missing $u\\in V_0$ case is harmless. The base case $n=1$ is true ($u=z$ uses 0 releases) rather than vacuous."),
 missing_hypothesis=None, stated_elsewhere="log base 2 forced by '2 log(n/2) = 2 log(n) − 2'", counterexample=None, checks=["checks/C12_C14_logs.py"],
 passes=dict(restate="Number of noisy released distances composing d(z,u) <= 2 log2 n.", attack="Small n, odd n with |T_0| = ceil(n/2): T_0 adds 0, so OK.", proof_steps="base OK; partition OK; 'u in V_i, i in [t]' GAP (i=0 missing, trivial); IH on size <= n/2 OK; +2 OK", hypothesis_ledger="base-2 log is needed.", cross_statement="Consistent with C13."),
 alternate_readings=["base e: false at n=2 (constant only)"], prover_hint="prove", prover_note="Strong induction: c(m)+2 <= 2log2(n/2)+2 = 2log2 n for m <= n/2 (base 2).", new_claim_suggested=None))
R.append(dict(claim_id="C15", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor", category="Invalid inference",
 defect_location="proof of Lemma 3.2, Appendix A, privacy paragraph (l. 410)", exact_quote=q15,
 evidence=("$T_0=V\\setminus(V_1\\cup\\dots\\cup V_t)$ contains $z$ and $z^*$ and can have $\\lceil n/2\\rceil>n/2$ vertices. Example: the path $z-a-b$ rooted at $z$ ($n=3$) has $z^*=a$ and $V_0=\\{z,a\\}$. "
  "So 'each tree has at most n/2 vertices' is false, and the number of levels is $\\lceil\\log_2 n\\rceil$, not $\\log n$. For $n=3$ the simulation gives 2 levels, and the edge $(z,a)$ is released at both levels (as $d(z,z^*)$ at level 1 and $d(z^*,a)$ with $z^*=z$ in $T_0$ at level 2), each time with $\\mathrm{Lap}(\\log_2 3/\\varepsilon)$ noise. "
  "Two independent Laplace releases of the same sensitivity-1 value at scale $b$ have privacy loss exactly $2/b=2\\varepsilon/\\log_2 3\\approx1.26\\varepsilon>\\varepsilon$. With natural log it is $2\\varepsilon/\\ln3\\approx1.82\\varepsilon$. "
  "Over random trees $n\\le39$, the maximum number of levels an edge is released at is $1.29\\log_2 n$ (checks/C15_centroid_depth.py). The algorithm as specified is therefore not $\\varepsilon$-DP. Using $\\mathrm{Lap}(\\lceil\\log_2 n\\rceil/\\varepsilon)$ fixes this without changing the $O(\\cdot)$ accuracy. Lemma 3.2 survives, hence minor."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample="path z-a-b rooted at z (n=3): edge (z,a) is released at 2 levels with Lap(log2(3)/eps) noise, privacy loss 2eps/log2 3 > eps",
 checks=["checks/C15_centroid_depth.py"],
 passes=dict(restate="Per level sensitivity 1, Lap(log n/eps) gives eps/log n-DP; depth <= log n; composition gives eps-DP.", attack="Odd n: T_0 of size ceil(n/2) gives depth ceil(log2 n).",
  proof_steps="per-level sensitivity 1 OK (released paths edge-disjoint within a level); Lemma 2.3 OK; 'each tree at most n/2' WRONG for T_0; depth log n WRONG (ceil log2 n); composition with k = log n non-integer GAP",
  hypothesis_ledger="Lemma 2.1 needs k mechanisms with eps/k each; here there are ceil(log2 n) mechanisms at eps/log n each.", cross_statement="The centroid fact is stated as 'fewer than n/2', but the children bound used is 'at most n/2'; neither covers T_0."),
 alternate_readings=["If 'log' is read as ceil(log2 n) throughout, the step is correct. The paper says base 2 or e (l. 477), not ceiling."],
 prover_hint="refute", prover_note="n=3 path: 2 levels > log2 3, so composition gives 2eps/log2 3 > eps.", new_claim_suggested=None))
R.append(dict(claim_id="C16", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None, defect_location=None, exact_quote=None,
 evidence=("$d_T(x,y)=d(z,x)+d(z,y)-2d(z,v_{x,y})$ (the lowest-common-ancestor identity) is correct in a tree. The estimate is post-processing of the Lemma 3.2 output, so it is $\\varepsilon$-DP. "
  "On the event that all root distances are within $\\beta$ (simultaneous, probability $1-\\gamma$, by the $\\log(n/\\gamma)$ version of Lemma 3.2), the error is $\\le4\\beta$. "
  "It inherits only the constant-factor privacy issue of C15, which is repairable. Minor: l. 181 refers to 'Theorem 3.2' (it is Lemma 3.2), and the corollary statement omits $n=|V|$."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="For a tree on n vertices: an eps-DP all-pairs release with error O(log^1.5 n log(n/gamma)/eps) w.p. 1-gamma.", attack="n=1,2 trivial; LCA = x or y fine.", proof_steps="LCA identity OK; post-processing OK; 4x error OK; simultaneous event OK", hypothesis_ledger="tree, eps, gamma as in Lemma 3.2.", cross_statement="Relies on the simultaneous (all-u) guarantee of Lemma 3.2, which Appendix A provides."),
 alternate_readings=[], prover_hint="prove", prover_note="Root distances + LCA identity + post-processing; error <= 4 * root-distance error.", new_claim_suggested=None))
json.dump({"reviews": R}, open(os.path.join(base, "audit", "adversary_B.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok", len(R))
