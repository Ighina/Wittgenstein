import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
P = open(os.path.join(AUD, '..', 'paper.md'), encoding='utf8').read()
q50 = "By basic composition (Lemma 2.1), running the $s$, $\\varepsilon/(2s)$-DP mechanisms and the single $\\varepsilon/2$-DP mechanism is $\\varepsilon$-DP. In particular, we note that we do not release any shortest path trees themselves, hence no shortest path information is revealed."
q51 = "max_{u,v∈V} |d_T(u, v) − 𝑑̃_T(u, v)| ≤ O(k · n^{1/k} · log^{1.5}(n) · log(n · t · k/γ)/ε)"
q52 = "P[d(u, p_{i+1}(u)) ≤ d(u, A^r_i - {w})] ≥ 1 - (1 - 1/(2|A^r_i|))^{|A_{i+1}|}"
for q in (q50, q51, q52):
    assert q in P, q
R = [
 {"claim_id": "C50", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.82,
  "severity": "critical", "category": "Misapplied result",
  "defect_location": "proof of Theorem 3.1, privacy paragraph (l. 144)",
  "exact_quote": q50,
  "evidence": "Lemma 3.2 (and its Appendix A proof, l. 402-410) is the tree mechanism for a **fixed** tree $T_z$. The centroid decomposition, and so *which* quantities get *which* Laplace noise, is determined by the tree, and sensitivity 1 is argued for that fixed decomposition. In Theorem 3.1 the $T_z$ are shortest-path trees of $G$, so their topology is a function of the private weights $w$. Lemma 2.1 composes mechanisms that are each $\\varepsilon/(2s)$-DP, and $w\\mapsto M_{T_z(w)}(w)$ is not shown to be one of them. Saying 'we do not release the trees' does not fix this, because the noise *correlation structure* of the released $\\tilde d(z,\\cdot)$ reveals the tree.\n\nConcrete witness (checks/C50_tree_dependent_dp.py): triangle $z,a,b$ with $w(z,a)=w(a,b)=1$, $w(z,b)=2+\\eta$, against the neighbour $w'(z,b)=2-\\eta$ ($\\|w-w'\\|_1=2\\eta\\le1$). The SPT from $z$ is the path $z\\!-\\!a\\!-\\!b$ under $w$ (centroid $a$: $x_a=1+Y_1$, $x_b=x_a+1+Y_2$) and the star under $w'$ (centroid $z$: $x_a,x_b$ independent). For $S_R=\\{x_a-1\\in[R,R+1],\\,x_b-x_a-1\\in[0,1]\\}$:\n```\nb=1  R=20 : P_w(S)/P_w'(S) = 7.2e8\nb=1  R=100: P_w(S)/P_w'(S) = 4.0e43\nb=10 R=100: P_w(S)/P_w'(S) = 2.3e4\n```\nThe ratio grows without bound in $R$ at every noise scale. So for these neighbours the combined release of the tree mechanisms is not $\\varepsilon$-DP for any finite $\\varepsilon$. Whether the final post-processed output $d(u,v)$ of Theorem 3.1 also leaks is not settled here; either way the paper's privacy argument does not hold.",
  "missing_hypothesis": "the tree fed to Lemma 3.2 must be data-independent (public), or itself chosen privately",
  "stated_elsewhere": None,
  "counterexample": "triangle z,a,b; w=(1,1,2+eta) vs w'=(1,1,2-eta): the SPT from z changes from path to star, and the density ratio of the tree-mechanism outputs has no bound",
  "checks": ["checks/C50_tree_dependent_dp.py"],
  "passes": {"restate": "Releasing, for each z in S, Lemma 3.2's eps/(2s)-DP mechanism on the SPT T_z, plus eps/2 input perturbation, is eps-DP by Lemma 2.1.",
             "attack": "Near a tie, neighbouring weights change the SPT. The Appendix-A noise structure changes with it, giving an explicit likelihood ratio with no bound.",
             "proof_steps": "Lemma 3.1 eps/2-DP: OK (public topology). Each tree mechanism eps/(2s)-DP: WRONG (Lemma 3.2 assumes a fixed T_z; here T_z depends on w). Composition: inherits WRONG. 'trees not released, hence no leakage': WRONG (the structure leaks through noise correlations).",
             "hypothesis_ledger": "Lemma 3.2's hypothesis 'T_z a (fixed) tree' fails: T_z = T_z(w).",
             "cross_statement": "The same issue would affect Theorem 3.2 (Appendix B) and Theorem 4.3 (the trees T_i^r are built from data-dependent shortest-path trees and clusters)."},
  "alternate_readings": ["If T_z were a tree of the public topology chosen independently of w (e.g. a hop-count BFS tree), privacy would hold. But then d_{T_z}(z,u) != d_G(z,u), and the Case A accuracy argument (l. 152) fails."],
  "prover_hint": "refute", "prover_note": "Informal: a 3-vertex triangle with near-tie weights flips the SPT, and the Appendix-A tree-mechanism output densities then have no bounded ratio.",
  "new_claim_suggested": None},
 {"claim_id": "C51", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.9,
  "severity": "critical", "category": "Algebraic manipulation",
  "defect_location": "proof of Theorem 4.3, display (3), first line (l. 340)",
  "exact_quote": q51,
  "evidence": "Corollary 4.1 at privacy $\\varepsilon'=\\varepsilon/(tk)$ and failure $\\gamma'=\\gamma/(tk)$ gives error $O(\\log^{1.5}n\\log(n/\\gamma')/\\varepsilon') = O(t k\\log^{1.5}n\\log(ntk/\\gamma)/\\varepsilon)$. Since $t=\\lceil 100 n^{1/k}\\log n\\rceil$ (l. 216), $tk=\\Theta(k n^{1/k}\\log n)$, so the first line of (3) drops a factor of $\\log n$. The second line and Theorem 4.3 carry the same loss. checks/C51_display3_ratio.py ($\\gamma=1/2$):\n```\nk=2 n=1e6 : true/line1=1381.6  true/line2=6106.8\nk=2 n=1e48: true/line1=11052.4 true/line2=36732.6\n```\nThe ratio grows like $\\log n$, so (3) is false as an $O(\\cdot)$ statement at fixed $k=2$. The loss is real, not only bookkeeping. The leaf-level releases are i.i.d. Lap$(b)$ with $b=tk\\log n/\\varepsilon$, and their maximum over about $n/2$ leaves is roughly $b\\log n \\approx 100k n^{1/k}\\log^3 n/\\varepsilon$. That exceeds the right-hand side of (3) by a factor of about $\\sqrt{\\log n}$ (735 at $n=10^6$, 2174 at $10^{48}$). The correct bound is $O(k n^{1/k}\\log^{3.5}(n)\\log(1/\\gamma)/\\varepsilon)$.",
  "missing_hypothesis": None, "stated_elsewhere": None,
  "counterexample": "k=2, gamma=1/2, n -> infinity: t k log^1.5 n log(ntk/gamma) / (k n^{1/2} log^2.5 n log 2 log 2) ~ 100 log n / (log 2)^2 -> infinity",
  "checks": ["checks/C51_display3_ratio.py"],
  "passes": {"restate": "The per-tree max error from Cor. 4.1 at eps/(tk), gamma/(tk) is O(k n^{1/k} log^{1.5} n log(ntk/gamma)/eps) = O(k n^{1/k} log^{2.5} n log k log(1/gamma)/eps).",
             "attack": "Substitute t: a factor of log n is missing, and the numerical ratio diverges.",
             "proof_steps": "Cor 4.1 rescaling, error scales as tk/eps: OK. tk -> k n^{1/k}: WRONG (t = Theta(n^{1/k} log n)). log(ntk/gamma)=O(log n log k log(1/gamma)) by Prop E.2: OK (loose).",
             "hypothesis_ledger": "k in [2, log2 n] and gamma in (0,1/2] are used; neither recovers the log n.",
             "cross_statement": "Theorem 4.3's stated log^{2.5} depends on (3) and should be log^{3.5}. The '~O(k n^{1/k})' call count at l. 212 hides the log."},
  "alternate_readings": ["If 'O' meant O-tilde there would be no error. But the line tracks log powers explicitly and the theorem states log^{2.5}."],
  "prover_hint": "refute", "prover_note": "Show that tk*log^1.5 n*log(ntk/g) / (k n^{1/k} log^2.5 n log k log(1/g)) is unbounded for k=2 (it is >= 100 log n/(log 2)^2).",
  "new_claim_suggested": None},
 {"claim_id": "C52", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.9,
  "severity": "critical", "category": "Invalid inference",
  "defect_location": "proof of Lemma 4.5, display at l. 272 (repeated at l. 282)",
  "exact_quote": q52,
  "evidence": "This step multiplies the per-vertex failure probabilities over $v\\in A_{i+1}$ as if the events $\\{v \\text{ precedes } A^r_i-\\{w\\} \\text{ in } O_u\\}$ were independent. They all involve the same random set $A^r_i-\\{w\\}$. Given that set, failure is $\\{\\text{no } A_{i+1}\\text{-vertex before rank } m\\}$, where $m$ is the rank of its nearest element. So the failures are positively correlated (Jensen: $E[(1-m/n)^N]\\ge(1-E[m]/n)^N$), and the product is not an upper bound. The true failure probability is driven by the chance that $A^r_i$ has two vertices very close to $u$. That chance is of order $(|A^r_i|/|A_{i+1}|)^2$, inverse-polylog rather than $n^{-7}$.\n\nSimulation of Algorithm 2's actual sampling with $k=3$, $i=1$, for one vertex $u$ with distinct distances (checks/C52_tz_sampling_sim.py):\n```\nn=1e6 base e |A^r_1|=100 t=138156: P[some r fails for this u]~0.050, mean #failing r=0.06; paper per-r bound 6.5e-76; Lemma 4.5 claims <= 1e-12\nn=1e6 base 2 t=199316:              P[some r fails]~0.040\nn=125^3      |A^r_1|=125 t=181062:  P[some r fails]~0.120\n```\nPer $(u,r)$ the failure probability is $\\approx 0.06/t\\approx 4\\times10^{-7}$, against the displayed bound $(1-1/(2|A^r_i|))^{|A_{i+1}|}\\approx 10^{-280}$. Lemma 4.5's 'for all $u$ with probability $1-1/n^2$' fails already for a single $u$ (5% vs $10^{-12}$). The failure rate grows with $n$: heuristically the expected number of failures, $\\approx t\\,(|A^r_i|/t)^2$, goes to infinity for $k=3$.",
  "missing_hypothesis": None, "stated_elsewhere": None,
  "counterexample": "k=3, n=10^6, any graph with distinct distances from u: the Monte Carlo probability that d(u,p_2(u)) <= d(u, A^r_1-{w}) fails for some r is about 0.05",
  "checks": ["checks/C52_tz_sampling_sim.py"],
  "passes": {"restate": "For fixed u,i,r with w the nearest A^r_i-vertex: P[d(u,A_{i+1}) <= d(u, A^r_i-{w})] >= 1-(1-1/(2|A^r_i|))^{|A_{i+1}|}.",
             "attack": "Direct simulation of the sampling at l. 216 gives a per-r failure of about 4e-7, against a bound of about 1e-280.",
             "proof_steps": "Marginal P[v precedes A^r_i-{w}] >= 1/(2|A^r_i|): OK (approximately, ignoring the conditioning on w). Product over v in A_{i+1}: WRONG (shared random set; failures positively correlated). Prop E.1 to n^{-7}: inherits. Union bound to 1-1/n^2: inherits.",
             "hypothesis_ledger": "The Lemma 4.4 event |A_{i+1}| >= t/4 n^{1-(i+2)/k} holds in the simulation (|A_2| ~ 0.93 t); k=3 lies in [2, log2 n].",
             "cross_statement": "Theorem 4.3 (l. 343) uses Lemma 4.5 to place u in C^m(w), so the 1/n^2 term in Theorem 4.3's success probability is unsupported."},
  "alternate_readings": ["If A_{i+1} were sampled independently of A^r_i, the per-v marginal would be fine, but the union would still need the joint law. No reading makes the product valid."],
  "prover_hint": "refute", "prover_note": "Informal/probabilistic: exhibit two A^r_i vertices landing at small rank. The simulation gives about 5% failure at n=1e6, k=3.",
  "new_claim_suggested": None},
]
json.dump({"reviews": R}, open(os.path.join(AUD, 'audit', 'adversary_G.json'), 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)
print("ok")
