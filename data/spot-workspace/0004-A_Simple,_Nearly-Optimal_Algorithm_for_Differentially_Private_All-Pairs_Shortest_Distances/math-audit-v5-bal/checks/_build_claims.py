import json
from pathlib import Path

AUD = Path(__file__).resolve().parent.parent
PAPER = AUD.parent / "paper.md"
L = PAPER.read_text(encoding="utf-8").split("\n")


def q(line, anchor, n):
    s = L[line - 1]
    i = s.find(anchor)
    assert i >= 0, (line, anchor)
    return s[i:i + n]


C = []


def add(cid, label, typ, loc, sl, pl, kq, rest, assum, defs, deps, cited, strat, form, note, tgt, errp):
    C.append(dict(claim_id=cid, label=label, type=typ, location=loc, statement_lines=sl, proof_lines=pl,
                  key_quote=kq, restatement=rest, assumptions=assum, definitions=defs, depends_on=deps,
                  cited_results=cited, proof_strategy=strat, formalizable=form, formalizability_note=note,
                  verification_target=tgt, error_potential=errp))


S2 = "2 Preliminaries"
add("C01", "Lemma 2.1 (Basic Composition)", "LEMMA", S2, [85, 85], None, q(85, "If we run k mechanisms", 60),
    "For eps, delta in [0,1] and k in N, running k mechanisms each (eps/k, delta/k)-DP is (eps, delta)-DP.",
    ["stated: eps, delta in [0,1]"], ["(eps,delta)-DP, Def 2.3 l.77"], [], ["[DMNS06, DL09] basic composition"],
    "cited", "NO", "Requires a measure-theoretic DP framework absent from Mathlib; cited standard result.", "citation",
    ["hypothesis mismatch with cited form"])
add("C02", "Lemma 2.2 (Advanced Composition)", "LEMMA", S2, [87, 89], None, q(87, "each mechanism is (", 50),
    "For eps, delta in (0,1], k mechanisms each (eps/(2 sqrt(2k log(2/delta))), delta/(2k))-DP compose to (eps, delta)-DP; remark l.89: pure eps/(2sqrt(2k log(2/delta)))-DP mechanisms also give (eps,delta)-DP.",
    ["stated: eps, delta in (0,1]"], ["Def 2.3"], [], ["[DMNS06, DR14] advanced composition theorem"],
    "cited; parameters derived from Dwork-Rothblum-Vadhan", "NO",
    "Needs DP framework; check the parameter derivation informally/numerically against DR14 Thm 3.20.", "citation",
    ["constant in eps', delta' accounting", "k*eps'(e^eps'-1) term"])
add("C03", "Lemma 2.3 (Laplace mechanism)", "LEMMA", S2, [93, 95], None, q(95, "The Laplace mechanism", 40),
    "Adding iid Lap(Delta_1(f)/eps) noise to each coordinate of f gives an eps-DP mechanism.",
    [], ["Delta_1(f), Def 2.2 l.73"], [], ["[DMNS06]"], "cited", "NO", "Probability/DP framework.", "citation", [])
add("C04", "Lemma 2.4 (Laplace concentration)", "LEMMA", S2, [99, 100], None, q(99, "Let X", 30),
    "For X_1..X_t iid Lap(b), X = sum, gamma in (0,1): with prob >= 1-gamma, |X| < O(b sqrt(t) log(1/gamma)).",
    ["stated: gamma in (0,1)"], ["Lap(b)"], [], ["[CSS11] Lemma 2.8"], "cited", "NO", "Probability; cited.", "citation",
    ["exact form of CSS11 bound (sqrt(t log(1/gamma)) + log(1/gamma) vs sqrt(t) log(1/gamma))"])
add("C05", "Lemma 2.5 (Chernoff lower tail)", "LEMMA", S2, [104, 105], None, q(104, "Let X", 30),
    "For X ~ Binomial(n,p): P[X <= E[X]-lambda] <= exp(-lambda^2/(2E[X])).",
    [], [], [], ["[CL06]"], "cited", "NO", "Probability; cited.", "citation",
    ["applied to a non-binomial |A_i| (dependent inclusions)"])
SE = "Appendix E"
add("C06", "Proposition E.1", "PROPOSITION", SE, [461, 464], [466, 466], q(463, "(1-x)", 30),
    "For every real x in (0,1), real n > 0 and integer m >= 1: (1-x)^(m x^{-1} log n) <= n^{-m}.",
    ["stated: x in (0,1), n > 0, m in Z+"], ["log natural or base 2 (l.477)"], [], [],
    "Rewrite as n^{m x^{-1} log(1-x)}; show m x^{-1} log(1-x) <= -m via monotonicity of f(x)=m log(1-x)/x.",
    "YES", "", "lean", ["domain n>0 includes n<1 where log n<0 flips the inequality"])
add("C07", "Proposition E.2 (1)", "PROPOSITION", SE, [470, 472], [475, 475], q(472, "1. ", 40),
    "For lambda>0 there is C such that for all alpha >= 2, gamma in (0,1/2]: log(alpha^{1+lambda}/gamma) <= C log(alpha/gamma). (Proof gives C = 1+lambda.)",
    ["stated: alpha >= 2, gamma in (0,0.5], lambda > 0"], ["O(.) with constant depending on lambda"], [], [],
    "gamma^{1/(1+lambda)} >= gamma.", "YES", "", "lean", ["constant depends on lambda"])
add("C08", "Proposition E.2 (2)", "PROPOSITION", SE, [470, 473], [477, 481], q(473, "2. ", 40),
    "There is C such that for all alpha >= 2, gamma in (0,1/2]: log(alpha/gamma) <= C log(alpha) log(1/gamma).",
    ["stated: alpha >= 2, gamma in (0,0.5]"], [], [], [],
    "log a + log b <= 2 max <= C product since both >= log 2.", "YES", "", "lean",
    ["natural log: log 2 < 1 so the 'max <= product' step needs a constant"])
S3 = "3 A Nearly-Optimal Algorithm for General Graphs"
add("C09", "Lemma 3.1", "LEMMA", S3, [117, 118], [120, 128], q(117, "Lemma 3.1.", 40),
    "For t in N, eps in (0,1], gamma in (0,0.5]: the input-perturbation algorithm (Lap(1/eps) noise on every edge weight, then shortest t-hop distances on the noisy graph) is eps-DP and with prob 1-gamma, max_{u,v} |d~^{(t)}(u,v) - d_G^{(t)}(u,v)| <= O(sqrt(t) log(n/gamma)/eps).",
    ["stated: t in N, eps in (0,1], gamma in (0,0.5]", "implicit: n >= 2"], ["d^{(t)} l.111", "Lap l.93"],
    ["C03", "C04", "C10", "C11", "C12"], ["[Sea16]", "[CGK+23]"],
    "Privacy by Laplace mechanism on w; accuracy by Lemma 2.4 applied to the noise along a path of <= t edges, union bound over n^2 pairs.",
    "NO", "Probabilistic algorithm guarantee; no Mathlib DP/graph framework. Reviewed informally.", "informal",
    ["noisy shortest path is data-dependent: need uniform bound over all <= t-hop paths, not one fixed path"])
add("C10", "Lemma 3.1, privacy step", "PROOF_STEP", S3, [120, 120], None, q(120, "the ", 120),
    "The function w -> (shortest distance between a pair) has l1 sensitivity 1 since a shortest path uses each edge at most once; releasing the noisy graph is eps-DP by Lemma 2.3 and t-hop distances are post-processing.",
    [], ["Def 2.2"], ["C03"], [], "sensitivity + post-processing", "NO", "DP framework.", "informal",
    ["sensitivity of the identity map w is what matters; the shortest-path sensitivity remark is irrelevant"])
add("C11", "Lemma 3.1, accuracy step", "PROOF_STEP", S3, [124, 124], None, q(124, "To achieve", 80),
    "Each noisy t-hop distance is a sum of at most t noisy edge weights, hence its error equals a sum of at most t Laplace variables; Lemma 2.4 gives O(sqrt(t) log(n^2/gamma)/eps) with prob 1-gamma/n^2.",
    [], [], ["C04"], [], "Lemma 2.4 per pair", "NO", "Probabilistic.", "informal",
    ["the minimising path in the noisy graph differs from the true one; error is not the noise sum of a fixed path"])
add("C12", "Lemma 3.1, log simplification", "DERIVATION", S3, [126, 128], None, q(126, "|", 20),
    "There is C such that for all n >= 2 and gamma in (0,1/2]: log(n^2/gamma) <= C log(n/gamma).",
    ["implicit: n >= 2"], [], ["C07"], [], "Prop E.2(1) with lambda = 1", "YES", "", "lean", [])
add("C13", "Lemma 3.2 (Theorem 4.1 in [Sea16])", "LEMMA", S3, [132, 132], [400, 416], q(132, "Lemma 3.2", 40),
    "For a rooted tree T_z on n vertices, eps in (0,1], gamma in (0,0.5]: there is an eps-DP algorithm releasing d(z,u) for all u that is O(log^{1.5}(n) log(n/gamma)/eps)-accurate with prob 1-gamma.",
    ["stated: eps in (0,1], gamma in (0,0.5]"], [], ["C01", "C03", "C04", "C14", "C15"],
    ["[Sea16] Thm 4.1", "[Wan15] centroids"],
    "Centroid recursion, depth log n, Lap(log n/eps) per level, <= 2 log n noisy terms per distance.", "NO",
    "Probabilistic algorithm guarantee.", "informal", ["centroid: 'fewer than n/2' vs 'at most n/2'", "subtree T_0 size"])
add("C14", "Lemma 3.2 proof, hop count", "PROOF_STEP", "Appendix A", [414, 414], None, q(414, "We will prove", 60),
    "If c(1) = 0 and for every n > 1, c(n) <= c(m) + 2 for some 1 <= m <= n/2, then c(n) <= 2 log_2 n.",
    ["implicit: log base 2 (2 log(n/2) = 2 log n - 2)"], [], [], [], "strong induction", "PARTIALLY",
    "Abstracted to the recursion on the number of vertices; the tree structure is not modelled.", "lean",
    ["subtree sizes may be up to n/2 not < n/2"])
add("C15", "Lemma 3.2 proof, privacy", "PROOF_STEP", "Appendix A", [408, 410], None, q(410, "Since each tree", 50),
    "Each recursion level releases distances on disjoint subtrees (sensitivity 1) with Lap(log n/eps): eps/log n-DP per level; depth <= log n; basic composition gives eps-DP.",
    [], [], ["C01", "C03"], [], "composition", "NO", "DP framework.", "informal",
    ["sensitivity of a level release: an edge weight change affects z->z* and z*->child distances; is it 1 per level?"])
SA = "4 / Appendix A"
add("C16", "Corollary 4.1 (Theorem 4.2 in [Sea16])", "COROLLARY", SA, [183, 183], [420, 422], q(183, "Corollary 4.1", 40),
    "For a tree T on n vertices, eps in (0,1], gamma in (0,0.5]: eps-DP all-pairs distances O(log^{1.5}(n) log(n/gamma)/eps)-accurate with prob 1-gamma.",
    ["stated: eps, gamma ranges"], [], ["C13", "C17"], ["[Sea16] Thm 4.2"], "root distances + LCA identity", "NO",
    "Probabilistic.", "informal", [])
add("C17", "Corollary 4.1 proof, LCA identity", "PROOF_STEP", "Appendix A", [422, 422], None, q(422, "Let v", 60),
    "d_T(x,y) = d(z,x) + d(z,y) - 2 d(z, lca(x,y)), so the estimate is a combination of four root-distance estimates and its error is at most four times theirs.",
    [], ["lowest common ancestor"], [], [], "tree path decomposition", "NO",
    "Needs tree/LCA infrastructure; elementary.", "informal", [])
add("C18", "Theorem 3.1", "THEOREM", S3, [136, 136], [140, 169], q(136, "Theorem 3.1.", 40),
    "For gamma in (0,0.5], eps in (0,1]: an eps-DP APSD algorithm with max error O(n^{1/3} log(n)^{11/6} log(1/gamma)/eps) with prob 1-gamma-1/n^2.",
    ["stated: gamma, eps ranges", "implicit: G connected, n >= 2, nonneg weights"], ["t = ceil(10 (n/s) log n) l.140"],
    ["C01", "C09", "C13", "C19", "C20", "C21", "C22", "C23", "C50"], ["[CGK+23] Lemma 3.1 ideas"],
    "Hitting set S of s roots + Lap-perturbed t-hop distances; min of the two estimates; balance s.", "NO",
    "Probabilistic algorithm guarantee.", "informal", ["inherits C09's sqrt(t) analysis", "balancing arithmetic"])
add("C19", "Theorem 3.1 proof, hitting probability", "PROOF_STEP", S3, [150, 150], None, q(150, "is $(1-s/n)", 40),
    "For real n >= 2, 0 < s < n, t = ceil(10 (n/s) log n) and integer l >= t: (1 - s/n)^l <= (1 - s/n)^t <= n^{-4}.",
    ["implicit: n >= 2, 0 < s < n"], ["t l.140"], ["C06"], [], "Prop E.1 with m = 10", "YES", "", "lean", [])
add("C20", "Theorem 3.1 proof, bound (1)", "APPLICATION", S3, [152, 156], None, q(154, "\\leq O(s", 40),
    "Lemma 3.2 applied to each of the s trees at privacy eps/(2s) and failure gamma/(2s) gives |d_G(u,v) - (d~(u,p_i)+d~(p_i,v))| <= O(s log^{1.5} n log(2sn/gamma)/eps); and d_G(u,v) = d_{T_{p_i}}(u,p_i) + d_{T_{p_i}}(p_i,v) when p_i on a shortest u-v path.",
    [], [], ["C13"], [], "apply Lemma 3.2 with eps/(2s)", "NO", "Probabilistic.", "informal",
    ["factor 2 from two estimates", "shortest-path tree containment"])
add("C21", "Theorem 3.1 proof, bound (2)", "DERIVATION", S3, [158, 162], None, q(160, "\\leq O(", 40),
    "With t = ceil(10(n/s)log n) and eps/2: sqrt(t) log(n/gamma)/eps = O(sqrt(n/s) log^{1.5}(n) log(1/gamma)/eps).",
    [], [], ["C09", "C08"], [], "Lemma 3.1 + Prop E.2", "YES", "", "python", [])
add("C22", "Theorem 3.1 proof, balancing", "DERIVATION", S3, [162, 169], None, q(162, "choosing $s", 50),
    "With s = n^{1/3}/log^{2/3}(n), s log^{1.5} n log(2sn/gamma) and sqrt(n/s) log^{1.5} n log(1/gamma) are both O(n^{1/3} log^{11/6}(n) log(1/gamma)); intermediate n^{1/3} log^{5/6}(n) log(2n^{4/3}/(gamma log^{2/3} n)).",
    [], [], ["C20", "C21", "C08", "C07"], [], "exponent arithmetic", "YES", "", "python", ["exponent arithmetic"])
add("C23", "Theorem 3.1 proof, min estimator two-sided", "PROOF_STEP", S3, [140, 148], None, q(142, "d(u,v) = ", 20),
    "The final estimate min{d~^{(t)}, min_z d~(z,u)+d~(z,v)} is within the error of the true distance: every candidate overestimates d_G minus error; in case A or B one candidate is within error above.",
    [], [], ["C09", "C13"], [], "case analysis", "NO", "Probabilistic.", "informal",
    ["lower side needs every candidate (not only the good one) to be accurate"])
add("C24", "Theorem 3.2", "THEOREM", "3 / Appendix B", [173, 173], [428, 441], q(173, "**Theorem 3.2.**", 40),
    "For gamma in (0,0.5], eps, delta in (0,1]: an (eps,delta)-DP APSD algorithm with error O(n^{1/4} log^2(n) sqrt(log(2/delta)) log(1/gamma)/eps) w.p. 1-gamma-1/n^2.",
    ["stated ranges"], [], ["C18", "C25", "C26", "C02", "C01"], [], "advanced composition across s trees, balance s",
    "NO", "Probabilistic.", "informal", [])
add("C25", "Theorem 3.2 proof, composition", "PROOF_STEP", "Appendix B", [428, 428], None, q(428, "By advanced composition", 60),
    "Running s mechanisms each eps/(4 sqrt(2 s log(2/delta)))-DP is (eps/2, delta)-DP by Lemma 2.2; plus eps/2 input perturbation gives (eps,delta) by Lemma 2.1; noise scale Lap(4 sqrt(2|S| log(2/delta)) log n/eps).",
    [], [], ["C02", "C01", "C13"], [], "Lemma 2.2", "NO", "DP framework.", "informal",
    ["the printed noise scale lacks a square root; read literally the error would be linear in s"])
add("C26", "Theorem 3.2 proof, balancing", "DERIVATION", "Appendix B", [432, 441], None, q(437, "in Line 1 we choose", 60),
    "With s = sqrt(n)/(log n sqrt(log(2/delta))), bounds (5) and (2) give O(n^{1/4} log^2(n) sqrt(log(2/delta)) log(1/gamma)/eps).",
    [], [], ["C21", "C08"], [], "exponent arithmetic", "YES", "", "python", [])
S41 = "4.1 Construction 1: Tree-Padding Spanner"
add("C27", "Lemma 4.1 (Theorem 2 in [ACE+20])", "LEMMA", S41, [193, 193], None, q(193, "Lemma 4.1", 40),
    "For k in Z+, an algorithm finds k n^{1/k} spanning trees of G such that every pair u,v has a tree T with d_T(u,v) <= O(k log log n) d_G(u,v).",
    [], [], [], ["[ACE+20] Thm 2"], "cited", "NO", "Cited graph-theory result.", "citation",
    ["tree count k n^{1/k} vs the cited count"])
add("C28", "Theorem 4.1", "THEOREM", S41, [197, 197], [199, 206], q(197, "**Theorem 4.1.**", 40),
    "For gamma in (0,0.5], k in Z+, eps in (0,1]: an eps-DP APSD algorithm that is (O(k log log n), O(k n^{1/k} log^{2.5}(n) log(k) log(1/gamma)/eps))-accurate w.p. 1-gamma.",
    ["stated: k in Z+ (includes k = 1)"], [], ["C27", "C16", "C01", "C29"], [],
    "Cor 4.1 on each tree at eps/(k n^{1/k}), union bound, take min", "NO", "Probabilistic.", "informal",
    ["log(k) factor vanishes at k = 1"])
add("C29", "Theorem 4.1 proof, log simplification", "DERIVATION", S41, [200, 206], None, q(206, "where the equality", 50),
    "There is C such that for all n >= 2, k in Z+, gamma in (0,1/2]: log(n/(gamma/(k n^{1/k}))) <= C log(n) log(k) log(1/gamma) (so O(k n^{1/k} log^{1.5} n log(n k n^{1/k}/gamma)) equals O(k n^{1/k} log^{2.5} n log k log(1/gamma))).",
    ["stated: k in Z+"], [], ["C07", "C08"], [], "Prop E.2", "YES", "", "lean", ["log k = 0 at k = 1"])
add("C30", "Theorem 4.2", "THEOREM", "4.1 / Appendix C", [210, 210], [445, 449], q(210, "**Theorem 4.2.**", 40),
    "For gamma in (0,0.5], k in Z+, eps,delta in (0,1]: an (eps,delta)-DP APSD algorithm that is (O(k log log n), O(sqrt(k) n^{1/(2k)} log^{2.5} n log k sqrt(log(2/delta)) log(1/gamma)/eps))-accurate w.p. 1-gamma.",
    ["stated: k in Z+"], [], ["C27", "C16", "C02", "C29"], [], "advanced composition over k n^{1/k} trees", "NO",
    "Probabilistic.", "informal", ["log(k) factor at k=1", "printed per-tree privacy lacks square root"])
add("C31", "Introduction: (eps,delta) additive error of the constructions", "EQUATION", "1 Introduction", [41, 41], None,
    q(41, "reducing the additive error", 60),
    "Intro (l.41, l.51): the (eps,delta) additive error is O(sqrt(k n^{1/(2k)})/eps), to be compared with Theorems 4.2/4.4 and the abstract: O~(sqrt(k) n^{1/(2k)}/eps).",
    [], [], ["C30", "C48"], [], "consistency", "PARTIALLY",
    "A consistency claim between two printed bounds; checked informally/numerically.", "informal",
    ["sqrt(k n^{1/(2k)}) = sqrt(k) n^{1/(4k)} differs from sqrt(k) n^{1/(2k)}"])
S42 = "4.2 Construction 2: Thorup-Zwick packing"
add("C32", "Lemma 4.2", "LEMMA", S42, [226, 226], [228, 232], q(226, "For all r", 40),
    "For distinct centers w1 != w2 in A^r_i, the clusters C^r(w) = {u : d(w,u) < d(u, A^r_i - {w})} are disjoint.",
    [], ["C^r(w) l.218", "d(v,S) = min l.214"], [], [], "chain of strict inequalities", "YES", "", "lean",
    ["needs symmetric d"])
add("C33", "Lemma 4.3", "LEMMA", S42, [236, 236], [238, 243], q(236, "Each vertex", 50),
    "Each vertex has the same probability of being in A^r_i (namely n^{-(i+1)/k}) and in A_i.",
    ["implicit: n^{1-(i+1)/k} integers"], [], ["C34"], [], "induction on i", "NO",
    "Probabilistic sampling; the identity step is C34.", "informal", ["sizes are not integers"])
add("C34", "Lemma 4.3 proof, identity", "EQUATION", S42, [240, 243], None, q(242, "\\frac{", 60),
    "For n > 1, k >= 1, real i: n^{-(i+2)/k} + (1 - n^{-(i+2)/k}) (n^{1-(i+1)/k} - n^{1-(i+2)/k})/(n - n^{1-(i+2)/k}) = n^{-(i+1)/k}.",
    ["implicit: n > 1 so the denominator is nonzero when (i+2)/k > 0"], [], [], [], "algebra", "YES", "", "lean", [])
add("C35", "Lemma 4.4", "LEMMA", S42, [256, 256], [245, 302], q(256, "Lemma 4.4.", 50),
    "Under 2 <= k <= floor(log n/log 2) (l.222) and t = ceil(100 n^{1/k} log n): with probability >= 1 - 1/(2n^2), |A_i| >= (t/4) n^{1-(i+1)/k} for all i in [k-1].",
    ["stated l.222: 2 <= k <= floor(log n / log 2)"], ["t l.216", "A_i l.216"], ["C33", "C36", "C37", "C38", "C05"], [],
    "E[X_i] > (t/2)|A^r_i|; Chernoff", "PARTIALLY",
    "Probabilistic. A Lean statement of the necessary condition (event non-empty) was rejected twice by the statement auditor as a weakened conclusion; retargeted to informal. The defective proof step is C37 (Lean).", "informal",
    ["(t/4) n^{1-(i+1)/k} can exceed n"])
add("C36", "Lemma 4.4 proof, (1-x)^t bound", "PROOF_STEP", S42, [249, 254], None, q(251, "\\geq n", 60),
    "For x in [0,1] and natural t: (1-x)^t <= 1/(1+xt).",
    [], [], [], [], "(1-x)^t(1+x)^t <= 1 and Bernoulli", "YES", "", "lean", [])
add("C37", "Lemma 4.4 proof, |A^r_i| t <= n", "PROOF_STEP", S42, [300, 300], None, q(300, "the last inequality follows from", 60),
    "For n >= 2, 2 <= k <= floor(log n/log 2), i in [k-1], t = ceil(100 n^{1/k} log n): n^{1-(i+1)/k} * t <= n (used to get E[X_i] > (t/2)|A^r_i|).",
    ["stated l.222"], [], [], [], "asserted", "YES", "", "lean", ["false for small i or large k"])
add("C38", "Lemma 4.4 proof, Chernoff tail value", "PROOF_STEP", S42, [294, 298], None, q(298, "= n", 40),
    "For real n >= 2, k >= 1: exp(-(50/8) n^{1/k} log n) <= 1/(2 n^3).",
    [], [], [], [], "n^{1/k} >= 1", "YES", "", "lean", [])
add("C39", "Lemma 4.5", "LEMMA", S42, [290, 290], [258, 306], q(290, "Lemma 4.5.", 60),
    "For all i in [k-2], r in [t], u in V: if w in A^r_i is closest to u, then d(u, p_{i+1}(u)) <= d(u, A^r_i - {w}) w.p. >= 1 - 1/n^2.",
    ["l.222 range of k", "l.306: n sufficiently large"], [], ["C33", "C35", "C40", "C41", "C42", "C06", "C52"], [],
    "random ordering argument + Lemma 4.4 + union bound", "NO", "Probabilistic.", "informal",
    ["relies on Lemma 4.4", "'n sufficiently large' hidden", "independence of A_{i+1} and A^r_i"])
add("C40", "Lemma 4.5 proof, sum-integral bound", "PROOF_STEP", S42, [260, 270], None, q(268, "≥ (1 - ", 50),
    "For integers n >= 1, m >= 1 with 2m <= n: (1/n) sum_{j=1}^n (1 - j/n)^{m-1} >= 1/(2m).",
    ["stated: |A^r_i|/n <= 1/2"], [], [], [], "Riemann sum >= integral; Bernoulli", "YES", "", "lean", [])
add("C41", "Lemma 4.5 proof, 1 - n^{-7}", "PROOF_STEP", S42, [272, 278], None, q(274, "≥ 1 - ", 50),
    "For n >= 2, k >= 2 with n^{1/k} >= 2, i in [k-2] (real), t = ceil(100 n^{1/k} log n), m = n^{1-(i+1)/k}: 1 - (1 - 1/(2m))^{(t/4) n^{1-(i+2)/k}} >= 1 - n^{-7}.",
    ["stated l.222"], [], ["C06"], [], "Prop E.1", "YES", "", "lean", [])
add("C42", "Lemma 4.5 proof, union bound size", "PROOF_STEP", S42, [306, 306], None, q(306, "by a union bound", 60),
    "t k <= (100/log 2) n^{1/k} log^2 n <= n^3 for n large; hence t k/n^6 <= 1/n^3 <= 1/(2n^2).",
    ["n sufficiently large"], [], [], [], "arithmetic", "YES", "", "python",
    ["ceiling dropped", "'sufficiently large' not quantified"])
add("C43", "Construction of T^r_i (spanning tree)", "PROOF_STEP", S42, [308, 312], None, q(310, "By the condition in step (1)", 60),
    "Adding the shortest-path trees of the disjoint clusters with centres in A^r_i yields a forest; modified Kruskal completes it to a spanning tree; |T| = t k.",
    [], [], ["C32"], [], "Kruskal", "NO", "Graph infrastructure; informal.", "informal",
    ["SPT of a cluster stays inside the cluster", "tree count t(k-1) vs t k"])
add("C44", "Lemma 4.6", "LEMMA", S42, [314, 314], [316, 316], q(314, "Lemma 4.6.", 60),
    "For all i in [k-1] and u in V, p_i(u) in B(u).",
    [], ["B(u) l.220 (index i undefined in the printed definition)"], [], ["[TZ05]"], "induction on i", "NO",
    "The printed bunch definition has a free index i; formalising would require choosing the TZ definition.",
    "informal", ["bunch definition ill-formed"])
add("C45", "Lemma 4.7 (stretch 2k-1)", "LEMMA", S42, [326, 326], [328, 332], q(326, "It remains to show", 60),
    "The swapping procedure returns d(w,u)+d(w,v) <= (2k-1) d_G(u,v).",
    [], [], ["C44"], ["[TZ05] stretch analysis"], "each swap increases d(w,u) by at most Delta", "PARTIALLY",
    "Statement label missing in the text; the pivot/bunch machinery would have to be modelled.", "informal", [])
add("C46", "Theorem 4.3", "THEOREM", S42, [336, 336], [338, 352], q(336, "Theorem 4.3.", 40),
    "For gamma in (0,0.5], eps in (0,1], k in {2..floor(log n/log 2)}: eps-DP APSD (2k-1, O(k n^{1/k} log^{2.5} n log k log(1/gamma)/eps))-accurate w.p. 1-gamma-1/n^2.",
    ["stated ranges"], [], ["C16", "C01", "C32", "C39", "C43", "C44", "C45", "C47", "C51"], [],
    "Cor 4.1 on t k trees + stretch", "NO", "Probabilistic.", "informal", [])
add("C47", "Theorem 4.3 proof, u,v in C^m(w)", "PROOF_STEP", S42, [343, 343], None, q(343, "w ∈ B(u) implies", 60),
    "w in B(u) and Lemma 4.5 imply u in C^m(w); similarly v; so some tree T* contains the shortest-path tree from w spanning u and v and d~(u,v) relates to d_{T*}.",
    [], [], ["C39", "C44"], [], "Lemma 4.5", "NO", "Probabilistic.", "informal",
    ["Lemma 4.5 hypothesis 'w closest to u in A^r_i' not established", "index i vs l mismatch"])
add("C48", "Theorem 4.4", "THEOREM", "4.2 / Appendix D", [356, 356], [453, 457], q(356, "Theorem 4.4.", 40),
    "For gamma in (0,0.5], eps,delta in (0,1], k in {2..floor(log n/log 2)}: (eps,delta)-DP APSD (2k-1, O(sqrt(k) n^{1/(2k)} log^{2.5} n sqrt(log(2/delta)) log k log(1/gamma)/eps))-accurate w.p. 1-gamma-1/n^2.",
    ["stated ranges"], [], ["C46", "C02"], [], "advanced composition over t k trees", "NO", "Probabilistic.",
    "informal", ["sqrt(t k) contains sqrt(log n)", "printed per-tree privacy lacks a square root"])
add("C49", "Optimality claim", "PROPOSITION", "Abstract / 1 / 5", [29, 29], None, q(29, "The latter matches the lower bound", 60),
    "The (eps,delta)-DP upper bound O~(n^{1/4}/eps) matches the Omega~(n^{1/4}) lower bound of [BDG+24] up to polylog factors.",
    [], [], ["C24"], ["[BDG+24]"], "comparison", "NO", "Comparison with a cited lower bound.", "citation",
    ["dependence on eps, delta"])

add("C50", "Theorem 3.1 proof, privacy step", "PROOF_STEP", S3, [144, 144], None, q(144, "By basic composition (Lemma 2.1)", 60),
    "Running Lemma 3.2 at eps/(2s) on each of the s shortest-path trees T_z (z in S) and the eps/2 input perturbation is eps-DP by basic composition; no shortest-path information is revealed because the trees are not released.",
    ["Lemma 3.2 is stated for a fixed (public) tree"], [], ["C01", "C13", "C09"], [],
    "basic composition", "NO", "DP of an algorithm whose tree topology depends on private weights; informal.", "informal",
    ["shortest-path trees depend on the private weights, so Lemma 3.2 (fixed tree) does not apply directly"])
add("C51", "Theorem 4.3 proof, display (3)", "DERIVATION", S42, [338, 342], None, q(340, "max_{u,v", 40),
    "Corollary 4.1 at privacy eps/(t k) and failure gamma/(t k) gives per-tree error O(t k log^{1.5} n log(n t k/gamma)/eps); display (3) writes this as O(k n^{1/k} log^{1.5} n log(n t k/gamma)/eps), i.e. it asserts t k = O(k n^{1/k}) with t = ceil(100 n^{1/k} log n).",
    ["stated l.222, 336 ranges"], ["t l.216"], ["C16", "C42"], [], "Cor 4.1 rescaled", "YES", "", "lean",
    ["t contains a log n factor that is dropped"])
add("C52", "Lemma 4.5 proof, independence step", "PROOF_STEP", S42, [272, 272], None, q(272, "P[d(u, p_{i+1}(u))", 60),
    "P[some v in A_{i+1} precedes A^r_i - {w} in O_u] >= 1 - (1 - 1/(2|A^r_i|))^{|A_{i+1}|}, i.e. the events for different v in A_{i+1} are treated as independent.",
    [], [], ["C40"], [], "product of per-vertex failure probabilities", "NO", "Probabilistic dependence structure.", "informal",
    ["events share the same random set A^r_i - {w}: positively correlated, product bound invalid"])

data = {"claims": C,"coverage_notes": ["Theorems 4.2 and 4.4 'truncated_suspect': each statement is one line (210, 356 / 443, 451) and fully covered; the checker's window runs into following paragraphs (and for 4.4 the long 5000-char window).",
 "Proof 'partial' items for Lemma 3.1, Thm 4.1, Lemma 4.2, Lemma 4.6/4.7, Thm 4.3, Thm 4.4, Prop E.1: proof_lines cover through the last proof line; the unmatched probe is the next paragraph (l.130, 208, 234, 321 base64 image, 334, 354, 459, 468).",
 "Lemma 4.4 and Lemma 4.5 proofs are interleaved out of order by the OCR (l.245-306); proof_lines are the enclosing ranges."]}
(AUD / "audit" / "claims.json").write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
print(len(C))
