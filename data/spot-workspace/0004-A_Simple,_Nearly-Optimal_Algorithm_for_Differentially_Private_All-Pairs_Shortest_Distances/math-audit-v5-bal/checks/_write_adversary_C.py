import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
P = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf8').read()
q18 = "In particular, we note that we do not release any shortest path trees themselves, hence no shortest path information is revealed."
q21 = "Since we are assuming that the true shortest path between $u$ and $v$ has at most $t$ edges, **Lemma 3.1** ensures that with probability $1 - \\gamma/2$,"
q24 = "By advanced composition (Lemma 2.2), running the s, ε/(4√2s log(2/δ))-DP mechanisms is (ε/2, δ)-DP."
for q in (q18, q21, q24):
    assert q in P, q

priv_ev = (
    "Lemma 3.2 (Sealfon) is a mechanism for a tree whose topology is public; its privacy proof (l. 408-410) adds Laplace noise "
    "to distances along a centroid decomposition fixed by the topology. In Algorithm 1 the trees $T_z$, $z\\in S$, are shortest-path "
    "trees of $G$ (l. 35; l. 152 needs $d_G(u,v)=d_{T_{p_i}}(u,p_i)+d_{T_{p_i}}(p_i,v)$, i.e. SPTs under the true weights), so their "
    "topology - hence the decomposition and the correlation structure of the released noise - is a function of the private weights. "
    "Not releasing the trees does not repair this: the released vectors have different noise structure on neighbouring inputs. "
    "Witness (checks/C18_privacy_spt.py): vertices z,a,b with $w(z,a)=1, w(a,b)=0.4, w(z,b)=1.6$ (SPT = path z-a-b, centroid a, "
    "outputs $(1+Y_1,\\,1.4+Y_1+Y_2)$) vs neighbour $w'(z,b)=1.2$ ($\\|w-w'\\|_1=0.4$; SPT = star, centroid z, outputs "
    "$(Y_0+1+Y_1,\\,Y_0+1.2+Y_2)$). Density ratio at $(1+L,1.2)$, scale b=1: L=10 -> 1.79e4, L=20 -> 3.95e8, L=40 -> 1.92e17 "
    "(log-ratio ~ L/b, unbounded), so the per-tree mechanism is not $\\varepsilon'$-DP for any finite $\\varepsilon'$ and basic "
    "composition cannot be applied. Alternate reading: if the SPTs were computed on the noisy graph (post-processing of the eps/2 "
    "release), privacy is fine but tree distances under true weights no longer equal $d_G$, so the identity at l. 152 / bound (1) fails. "
    "Either reading breaks the proof.")
lem31_ev = (
    "Bound (2) is Lemma 3.1 (C09; defect at its accuracy step l. 124, C11) applied with eps/2, gamma/2. Lemma 3.1's proof applies "
    "Lemma 2.4 to a single path of at most t edges, but the noisy t-hop distance is a minimum over exponentially many paths selected "
    "by the noise, so its error is not a sum of t fixed Laplace variables. Witness (checks/C21_lemma31_layered.py): layered graph "
    "u -> t layers of k vertices -> v, complete bipartite between consecutive layers, all weights 1, Lap(1/eps) noise, eps=1, "
    "gamma=0.5, k=t. Median error of the noisy (t+1)-hop distance vs $\\sqrt{t+1}\\log(n/\\gamma)$: t=8: 21.4 vs 14.7 (ratio 1.46); "
    "t=32: 143.9 vs 43.8 (3.28); t=128: 788 vs 118 (6.68); ratio/sqrt(t) stable at ~0.59, i.e. error = Theta(t log k/eps), not "
    "O(sqrt(t) log(n/gamma)/eps). For such a pair (shortest path has <= t hops: Case B) bound (2) fails for every fixed constant. "
    "With the correct O(t log(n/gamma)/eps) input-perturbation error, balancing s against n/s gives s ~ sqrt(n) and error ~ n^{1/2}, "
    "not n^{1/3}.")

R = []


def rv(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None,
                defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=[], passes={}, alternate_readings=[], prover_hint="prove", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    R.append(base)


rv(claim_id="C17", confidence=0.9,
   evidence="For a rooted tree, $d_T(x,y)=d(z,x)+d(z,y)-2d(z,\\mathrm{lca})$ (the two root paths share exactly the root-to-LCA segment). "
            "The estimate $\\tilde d(z,x)+\\tilde d(z,y)-2\\tilde d(z,v)$ has error $\\le|e_x|+|e_y|+2|e_v|\\le 4E$ on the event that all "
            "root distances are E-accurate (Lemma 3.2 as re-proved gives all n simultaneously, l. 398). LCA uses only the (public) tree topology. "
            "'sum of four distances' = coefficients 1,1,-2, absolute total 4: correct.",
   passes={"restate": "tree T, root z, all x,y: d_T(x,y)=d(z,x)+d(z,y)-2d(z,lca(x,y)); estimate error <= 4E",
           "attack": "x=y; x ancestor of y (lca=x); n=1: identity holds",
           "proof_steps": "path decomposition OK; error accumulation OK",
           "hypothesis_ledger": "tree topology public (needed by Lemma 3.2) - holds for a fixed tree; NOT for the data-dependent trees of Sec. 4 (outside this claim)",
           "cross_statement": "Lemma 3.2 is all-vertices simultaneous (l. 398), matching the use"},
   prover_note="Elementary: path(z,x) and path(z,y) share exactly path(z,lca); triangle inequality on errors.")

rv(claim_id="C18", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="critical", category="Misapplied result",
   defect_location="proof of Theorem 3.1, privacy paragraph (l. 144); also inherits Lemma 3.1 (l. 124) via bound (2) (l. 158-160)",
   exact_quote=q18, evidence=priv_ev + "\n\nSecond, independent defect: " + lem31_ev,
   counterexample="Privacy: 3-vertex graph (w vs w', ||w-w'||_1=0.4): density ratio of released (d~(z,a),d~(z,b)) unbounded. "
                  "Accuracy: layered graph with t=k, error/(sqrt(t) log(n/gamma)) grows like sqrt(t).",
   checks=["checks/C18_privacy_spt.py", "checks/C21_lemma31_layered.py", "checks/C22_balance.py"],
   passes={"restate": "exists eps-DP M with P[max_{u,v}|M(u,v)-d_G(u,v)| <= C n^{1/3} log^{11/6} n log(1/gamma)/eps] >= 1-gamma-1/n^2",
           "attack": "balancing arithmetic checks (C22); privacy and the sqrt(t) input-perturbation bound both fail on explicit instances",
           "proof_steps": "hitting set (C19) OK; Lemma 3.2 on SPT T_z privacy WRONG (topology data-dependent); basic composition OK given per-mechanism DP; "
                          "Case A bound (1) OK; Case B bound (2) WRONG (Lemma 3.1 false); min estimator OK; balancing OK",
           "hypothesis_ledger": "Lemma 3.2 implicitly needs a public tree (neighbours share the graph topology, Def 2.1, but SPT topology is not public). "
                                "Unstated: n large enough that s >= 1.",
           "cross_statement": "Lemma 3.2 privacy proof (l. 408-410) uses a fixed decomposition; Thm 3.1 applies it to weight-dependent SPTs. Lemma 3.1 (C09) counterexample propagates."},
   alternate_readings=["SPTs computed on the noisy graph from the eps/2 input perturbation: privacy then OK by post-processing, but "
                       "d_{T_{p_i}}(u,p_i)+d_{T_{p_i}}(p_i,v) under true weights is no longer d_G(u,v), so bound (1) fails; the proof breaks either way."],
   prover_hint="unclear",
   prover_note="Not formalisable (DP/probabilistic); informal verdict: proof broken (privacy of SPT-based Sealfon release; Lemma 3.1).",
   new_claim_suggested="Theorem 3.1 proof, privacy step (l. 144): Sealfon root-distance release on each shortest-path tree T_z is eps/(2s)-DP.")

rv(claim_id="C19", confidence=0.92,
   evidence="Prop E.1 with x=s/n, m=10: $(1-s/n)^t\\le n^{-10}\\le n^{-4}$; $l\\ge t$ since not-Case-B means every shortest path has >t hops; "
            "base-2 log fine since $\\log_2(1-x)\\le -x$. checks/C19_hitting.py: max $(1-s/n)^t n^4$ over $n<400$, $1\\le s<n$, ln and log2: "
            "0.00098 (<1). If S is drawn without replacement the probability is $\\binom{n-l}{s}/\\binom{n}{s}$, not literally $(1-s/n)^l$, but "
            "still $\\le e^{-sl/n}\\le n^{-10}$; exhaustive check n<200: 0 violations of $\\le n^{-4}$. Union bound $n^2\\cdot n^{-4}=n^{-2}$.",
   checks=["checks/C19_hitting.py"],
   passes={"restate": "n>=2, 0<s<n, t=ceil(10(n/s)log n), l>=t: (1-s/n)^l <= (1-s/n)^t <= n^{-4}",
           "attack": "n=2, s=1; s near n; log2 vs ln; without-replacement sampling",
           "proof_steps": "monotonicity in exponent OK; Prop E.1 with m=10 OK",
           "hypothesis_ledger": "0<s<n needed (x in (0,1))",
           "cross_statement": "Prop E.1 proof (l. 466) valid: m log(1-x)/x decreasing with limit -m"},
   alternate_readings=["S sampled with/without replacement or i.i.d. Bernoulli(s/n): bound holds in all three"],
   prover_note="pow_le_pow_of_le_one for l>=t, then (1-x)^t <= exp(-x t) <= exp(-10 log n) <= n^{-4} via Real.add_one_le_exp.")

rv(claim_id="C20", confidence=0.8,
   evidence="Lemma 3.2 at privacy $\\varepsilon/(2s)$, failure $\\gamma/(2s)$: error $O(\\log^{1.5}n\\cdot\\log(2sn/\\gamma)\\cdot 2s/\\varepsilon)$; two "
            "estimates per pair only double the constant; union over s trees gives $1-\\gamma/2$. With $T_{p_i}$ an SPT of G rooted at $p_i$ on a "
            "shortest u-v path, tree distances equal $d_G$ and sum to $d_G(u,v)$. Arithmetic sound. Caveat routed to C18: running Lemma 3.2 on these "
            "weight-dependent trees is not private (checks/C18_privacy_spt.py); the accuracy bound (1) itself is fine.",
   passes={"restate": "on the event all s trees accurate, |d_G(u,v)-(d~(u,p_i)+d~(p_i,v))| <= C s log^{1.5} n log(2sn/gamma)/eps",
           "attack": "p_i = u or v (d~(u,u) term covered by Lemma 3.2)",
           "proof_steps": "SPT identity OK; Lemma 3.2 rescaling OK; union bound OK",
           "hypothesis_ledger": "T_{p_i} must be an SPT under true weights (l. 35)",
           "cross_statement": "Lemma 3.2 privacy (public tree) vs SPT - reported on C18"},
   prover_note="Algebra: log(n/(gamma/(2s)))/(eps/(2s)) = 2s log(2sn/gamma)/eps.")

rv(claim_id="C21", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85, severity="critical", category="Misapplied result",
   defect_location="proof of Theorem 3.1, Case B, bound (2) (l. 158-160); root cause Lemma 3.1 accuracy step l. 124 (claims C09/C11)",
   exact_quote=q21,
   evidence=lem31_ev + " The step from Lemma 3.1 to (2) is itself arithmetically fine: $\\sqrt t=O(\\sqrt{(n/s)\\log n})$ and "
            "$\\log(2n/\\gamma)=O(\\log n\\log(1/\\gamma))$ (Prop E.2(2), alpha=2n), giving $\\sqrt{n/s}\\log^{1.5}n\\log(1/\\gamma)$. "
            "Orchestrator: the root defect is in C09/C11; do not double count.",
   counterexample="Layered graph, t=k layers of k vertices, unit weights: noisy t-hop error ~0.59*sqrt(t)*sqrt(t+1)*log(n/gamma) (t=128: 788 vs 118).",
   checks=["checks/C21_lemma31_layered.py"],
   passes={"restate": "for Case B pairs, |d~^(t)(u,v)-d(u,v)| <= C sqrt(n/s) log^{1.5} n log(1/gamma)/eps w.p. 1-gamma/2",
           "attack": "many equal-length t-hop paths: noisy minimum selects negative-noise edges",
           "proof_steps": "invoke Lemma 3.1 WRONG (lemma false); sqrt(t) and log simplification OK",
           "hypothesis_ledger": "Lemma 3.1 hypotheses met; the lemma itself fails",
           "cross_statement": "depends on C09; defect originates there"},
   prover_hint="refute",
   prover_note="Informal refutation: layered complete-bipartite graph gives error Theta(t log k/eps); Lean would need a probabilistic model.")

rv(claim_id="C22", confidence=0.88,
   evidence="checks/C22_balance.py (sympy): with $s=n^{1/3}/L^{2/3}$: $sL^{1.5}=n^{1/3}L^{5/6}$, $\\sqrt{n/s}L^{1.5}=n^{1/3}L^{11/6}$, "
            "$2sn=2n^{4/3}/L^{2/3}$ - matches the displayed intermediate. $\\log(2n^{4/3}/(\\gamma L^{2/3}))=O(\\log n\\log(1/\\gamma))$ by Prop E.2. "
            "Numeric sweep n in [2,1e32], gamma in [1e-9,0.5], ln/log2: max ratio of term (1) to $n^{1/3}L^{11/6}\\log(1/\\gamma)$ = 5.32 (bounded). "
            "Correct given (1) and (2); (2) itself is false (C21).",
   checks=["checks/C22_balance.py"],
   passes={"restate": "with s=n^{1/3}/log^{2/3} n both bounds are O(n^{1/3} log^{11/6} n log(1/gamma)/eps)",
           "attack": "n=2 (L<1 for ln), tiny gamma",
           "proof_steps": "exponents OK; Prop E.2 OK",
           "hypothesis_ledger": "needs s>=1 (asymptotic n)",
           "cross_statement": "inherits falsity of (2) but the step is valid"},
   prover_note="Real.rpow exponent arithmetic plus log of product splitting; explicit constant ~6 suffices for n>=2.")

rv(claim_id="C23", confidence=0.75,
   evidence="On the event that all tree releases and all n^2 noisy t-hop distances are E-accurate, every candidate is >= d - E: "
            "$\\tilde d(z,u)+\\tilde d(z,v)\\ge d_G(z,u)+d_G(z,v)-2E\\ge d_G(u,v)-2E$ (SPT distances equal d_G, triangle inequality) and "
            "$\\tilde d^{(t)}\\ge d^{(t)}-E\\ge d-E$ (infinite on both sides when no t-hop path); in Case A or B one candidate is <= d + E. "
            "So the min is two-sided accurate. The privacy sentence in this excerpt (l. 144) is defective - reported on C18; the accuracy of "
            "$\\tilde d^{(t)}$ relies on Lemma 3.1, refuted in C21.",
   passes={"restate": "|min{...}-d_G(u,v)| <= max(E1,E2) on the good event",
           "attack": "pairs with h>t: d^(t)=inf on both graphs",
           "proof_steps": "lower side OK (all candidates covered by simultaneous union bounds); upper side OK",
           "hypothesis_ledger": "SPTs under true weights",
           "cross_statement": "privacy defect at l. 144 -> C18"},
   prover_note="Min of candidates each >= d-E with one <= d+E lies in [d-E, d+E].")

rv(claim_id="C24", outcome="PROOF_DEFECT", error_detected=True, confidence=0.75, severity="critical", category="Misapplied result",
   defect_location="proof of Theorem 3.2 (Appendix B, l. 428): composition over the s shortest-path-tree releases; bound (2) reused (l. 430, 437)",
   exact_quote=q24,
   evidence="Same algorithm as Algorithm 1 with a smaller per-tree budget. Advanced composition (Lemma 2.2) needs each of the s mechanisms to be "
            "$\\varepsilon'$-DP; running Lemma 3.2 on weight-dependent shortest-path trees is not $\\varepsilon'$-DP for any finite $\\varepsilon'$ "
            "(checks/C18_privacy_spt.py: log density ratio ~ L/b, unbounded). It also reuses bound (2) from Lemma 3.1, refuted by "
            "checks/C21_lemma31_layered.py. Arithmetic otherwise fine: reading 'ε/(4√2s log(2/δ))' as $\\varepsilon/(4\\sqrt{2s\\log(2/\\delta)})$ "
            "(the only reading consistent with (5)); with $s=\\sqrt n/(L\\sqrt D)$ both terms equal $n^{1/4}L^2D^{1/4}\\log(1/\\gamma)$ (sympy), "
            "which is $\\le Cn^{1/4}L^2\\sqrt D\\log(1/\\gamma)$ since $D=\\log(2/\\delta)\\ge\\log 2$ - the stated bound is weaker than derived, not an error.",
   counterexample="Same 3-vertex privacy witness as C18 (per-tree release not DP); layered-graph witness for bound (2).",
   checks=["checks/C18_privacy_spt.py", "checks/C21_lemma31_layered.py", "checks/C22_balance.py"],
   passes={"restate": "exists (eps,delta)-DP M with error O(n^{1/4} log^2 n sqrt(log(2/delta)) log(1/gamma)/eps) w.p. 1-gamma-1/n^2",
           "attack": "neighbouring weights changing the SPT; Lemma 3.1 layered counterexample",
           "proof_steps": "advanced composition: premise WRONG (per-tree mechanism not DP); basic composition OK; (5) arithmetic OK; balancing OK (gives D^{1/4})",
           "hypothesis_ledger": "Lemma 2.1 stated for equal (eps/k, delta/k) shares, used for (eps/2,delta)+(eps/2,0): fine under the general version",
           "cross_statement": "same SPT/Lemma 3.2 mismatch as C18; Lemma 3.1 from C09"},
   alternate_readings=["literal '4√2·s·log(2/δ)' (no sqrt): error would scale with s, contradicting (5); charitable sqrt reading adopted",
                       "SPTs on the noisy graph: privacy OK but the SPT distance identity under true weights fails"],
   prover_hint="unclear",
   prover_note="Not formalisable; balancing arithmetic provable, privacy and Case-B bound fail.",
   new_claim_suggested="Theorem 3.2 proof, privacy step (l. 428): each Lemma 3.2 release on a shortest-path tree is eps'-DP.")

for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in P
json.dump({"reviews": R}, open(os.path.join(AUD, 'audit', 'adversary_C.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print("ok", len(R))
