import json, sys
D = sys.argv[1]
cond = ("Every running-time claim in this batch uses Theorem 2 (C07: triangle detection in $O(n^{7/3})$ / $O(m^{4/3})$ "
        "with error $\\le 10^{-30}$) as a black box. Theorem 2 is not reviewed in this batch. If C07 fails (its BFS$^+$ "
        "correctness argument depends on the Step-12 detection rule, which appears only in a figure the text does not "
        "reproduce; see assumptions.md), this claim falls with it. The step from C07 to this claim is sound on its own.")


def R(cid, conf, restate, attack, steps, ledger, cross, hint, note, checks, alt=None, evidence=""):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": evidence, "missing_hypothesis": None, "stated_elsewhere": None,
            "counterexample": None, "checks": checks,
            "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                       "hypothesis_ledger": ledger, "cross_statement": cross},
            "alternate_readings": alt or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


rv = []
rv.append(R("C32", 0.7,
 "For fixed $k=3\\ell$ ($\\ell\\ge1$) there is a randomized combinatorial algorithm that decides whether an $n$-vertex graph has a $K_k$. It runs in $O(n^{7k/9})$ time with one-sided error $\\le10^{-30}$. For $k=3\\ell+1$ the time is $O(n^{(7k+2)/9})$ and for $k=3\\ell+2$ it is $O(n^{(7k+4)/9})$.",
 "Exponents checked exactly (C34 script). Building the auxiliary graph costs $O(N^2\\ell^2)=O(n^{2k/3})\\le n^{7k/9}$, which is not dominant. The auxiliary graph has $N=O(n^\\ell)$ vertices, so Theorem 2 gives $O(N^{7/3})=O(n^{7\\ell/3})$. The error is one-sided: a single call for $k=3\\ell$ errs with probability $\\le10^{-30}$. For $k=3\\ell+1$ and $k=3\\ell+2$, enumerate 1 or 2 vertices and recurse into the common neighbourhood. A $K_k$ is missed only if the call on the right neighbourhood errs, which has probability $\\le10^{-30}$. No counterexample.",
 "construct aux graph: OK; aux graph has O(n^l) vertices: OK; G has K_k iff aux has triangle: OK (C33, brute force); runtime O(N^{7/3})=O(n^{7k/9}): OK given C07; k=3l+1, 3l+2 cases: GAP (proof says 'for simplicity, assume k=3l', but the extension is standard and the exponents are correct).",
 "Needs $\\ell\\ge1$ (implicit, since $k\\ge3$). 'k fixed' is used to treat the $\\ell^2$ edge tests per pair as $O(1)$.",
 "Uses C33 and C34 consistently. " + cond,
 "unclear", "Algorithmic; not formalizable. The combinatorial core is C33 and the arithmetic is C34.",
 ["checks/C33_aux_graph.py", "checks/C34_exponents.py"],
 evidence="Exponent identities verified symbolically: residuals 0 for all three cases. The k=100 case gives 78."))
rv.append(R("C33", 0.95,
 "Let $\\ell\\ge1$ and let $H$ be the graph on the $\\ell$-cliques of $G$, with $C_1\\sim C_2$ iff $C_1\\ne C_2$ and $C_1\\cup C_2$ is a $2\\ell$-clique. Then $G$ contains a $3\\ell$-clique iff $H$ contains a triangle.",
 "Forward direction: split $K_{3\\ell}$ into three disjoint $\\ell$-sets. Backward direction: $|C_i\\cup C_j|=2\\ell$ forces $C_i\\cap C_j=\\emptyset$, so the union of the three cliques has $3\\ell$ vertices and every pair of them lies in some $C_i\\cup C_j$, hence it is a clique. No loops occur, since $C\\cup C=C$ has size $\\ell<2\\ell$. An exhaustive/random brute force over 3000 (graph, $\\ell$) instances with $n\\le8$ and $\\ell\\in\\{1,2\\}$ found 0 mismatches (1005 positives). Under the loose reading where $C_1\\cup C_2$ only needs to be a clique of any size, the claim is false: for $G=K_3$ and $\\ell=2$, $H$ has a triangle but $G$ has no $K_6$. The paper writes '2ℓ–clique', so the size is part of the definition and this reading is uncharitable.",
 "single-sentence claim; the standard argument above is complete.",
 "Requires $\\ell\\ge1$: for $\\ell=0$, $H$ has a single vertex, so no triangle, while the empty 0-clique always exists. This case is outside the paper's scope ($k\\ge3$).",
 "Consistent with C32's use of it.",
 "prove", "Show disjointness via card(C1 ∪ C2) = 2l with card Ci = l, then IsNClique (3l) (C1 ∪ C2 ∪ C3); for the converse, split the clique's Finset into three parts. Require 1 ≤ l and C1 ≠ C2.",
 ["checks/C33_aux_graph.py"],
 alt=["2ℓ-clique = clique of size exactly 2ℓ (intended; claim true)",
      "C1∪C2 merely a clique (claim false, e.g. G=K3, ℓ=2)"],
 evidence="`tested 3000 positives 1005 mismatches 0`; loose reading: `aux triangle = True ; K6 present = False`."))
rv.append(R("C34", 0.95,
 "$(7/3)\\ell=7k/9$ for $k=3\\ell$; $1+7\\ell/3=(7k+2)/9$ for $k=3\\ell+1$; $2+7\\ell/3=(7k+4)/9$ for $k=3\\ell+2$; $k=100$ gives exponent 78; $7/9\\approx0.778$; $\\omega/3\\approx0.791$.",
 "Checked symbolically: all residuals are 0. $k=100=3\\cdot33+1$ gives $(700+2)/9=78$. $7/9=0.7778$, $2.372/3=0.7907$, and $k-7k/9=2k/9$ matches l. 36.",
 "pure arithmetic: OK.", "none", "Matches the Theorem 4 statement (C32).",
 "prove", "norm_num / ring over ℚ after substituting k = 3l+r.", ["checks/C34_exponents.py"],
 evidence="`3l: 0`, `3l+1: 0`, `3l+2: 0`, `k=100: 78`."))
rv.append(R("C41", 0.7,
 "$K_4$ detection reduces to $n$ triangle-detection calls on $G[N(v)]$ (at most $n$ vertices each), giving $O(n\\cdot n^{7/3})=O(n^{10/3})$ time with error $\\le10^{-30}$.",
 "Building $G[N(v)]$ costs $O(n^2)$ per $v$, so $O(n^3)$ in total, which is not dominant. The error is one-sided: a $K_4$ through $v$ is missed only if the call on $N(v)$ errs, so the probability of a miss is $\\le10^{-30}$, and it is smaller still because each of the four vertices is a chance to find it. The arithmetic is $1+7/3=10/3$. A side remark that is not a defect in the bound: l. 206 calls $O(n^{\\omega+1})$ the fastest known $K_4$ algorithm. Rectangular-matrix-multiplication methods (Eisenbrand–Grandoni) give $O(n^{\\omega(1,2,1)})\\approx n^{3.25}<n^{10/3}$, so 'improves the running time' holds only against the bound the paper quotes (or among combinatorial algorithms). This is a literature claim, not a mathematical error in the derived bound.",
 "reduction K4 -> K3 in N(v): OK; n calls x O(n^{7/3}): OK given C07; error bound: OK (one-sided).",
 "none beyond C07.", cond,
 "unclear", "Algorithmic; the only formal content is 1 + 7/3 = 10/3.", [],
 evidence="Arithmetic $n\\cdot n^{7/3}=n^{10/3}$."))
rv.append(R("C42", 0.75,
 "With threshold $x$: (i) check every low-degree vertex $v$ ($\\deg v\\le x$) for a $K_4$ through $v$ in $O(\\sum_{\\deg v\\le x}\\deg(v)^3)=O(mx^2)$; (ii) run the $O(n'^{10/3})$ $K_4$ algorithm on the subgraph induced by the high-degree vertices, which has $n'\\le2m/x$ vertices. The total is $O(mx^2+(m/x)^{10/3})$, which equals $O(m^{15/8})$ for $x=\\lfloor m^{7/16}\\rfloor$.",
 "On 300 random graphs, checked $\\sum_{\\deg\\le x}\\deg^3\\le2mx^2$ and $\\#\\{\\deg\\ge x\\}\\le2m/x$; both hold, and both follow from $\\sum\\deg=2m$. A $K_4$ avoiding all low-degree vertices lies inside the high-degree induced subgraph, so the case split is exhaustive. Balancing gives $x=m^{7/16}$ and both terms equal $m^{15/8}$. With the floor, the ratio to $m^{15/8}$ stays bounded (max ≈ 7.85 at small $m$). The comparison values $(\\omega+1)/2=1.686$ and $15/8=1.875>1.686$ are consistent with 'does not quite match'.",
 "low-degree K4 check O(mx^2): OK (deg^3 per vertex with O(1) adjacency tests); high-degree subgraph <= 2m/x vertices: OK; apply C41 on it: OK; balance: OK (C43).",
 "Adjacency matrix for O(1) edge tests (standing assumption, l. 144). $m\\ge1$ is needed for $x\\ge1$.",
 "Uses C41 and C43 consistently. " + cond,
 "unclear", "Algorithmic. The arithmetic is in C43; the counting facts sum_{deg<=x} deg^3 <= 2 m x^2 and #high <= 2m/x are easy Finset lemmas.",
 ["checks/C42_C43_K4.py"],
 evidence="`degree bounds hold on random graphs: True`; `m x^2 = m**(15/8) ; (m/x)^(10/3) = m**(15/8)`."))
rv.append(R("C43", 0.95,
 "For real $m>0$ and $x=m^{7/16}$: $mx^2=m^{15/8}$ and $(m/x)^{10/3}=m^{15/8}$. With $x=\\lfloor m^{7/16}\\rfloor$ and $m\\ge1$, the sum is $O(m^{15/8})$.",
 "Solving $mx^2=(m/x)^{10/3}$ gives $x^{16/3}=m^{7/3}$, so the unique positive solution is $x=m^{7/16}$. Both terms simplify to $m^{15/8}$. The floor version gives a bounded ratio (≤ 7.85 over the tested $m$, using $\\lfloor y\\rfloor\\ge y/2$ for $y\\ge1$).",
 "rpow algebra: OK.", "$m\\ge1$ for the floor version; $m>0$ for the real version.", "none.",
 "prove", "Real.rpow_natCast / Real.mul_rpow / ← Real.rpow_add; the exponents are 1 + 2·(7/16) = 15/8 and (1 − 7/16)·(10/3) = 15/8.",
 ["checks/C42_C43_K4.py"],
 evidence="`balance x = [m**(7/16), …complex roots]`; both terms equal `m**(15/8)`; floor ratio max 7.848."))
rv.append(R("C44", 0.7,
 "$K_6$: triangle detection in an auxiliary graph whose $m$ vertices are the edges of $G$ gives $O(m^{7/3})=O(n^{14/3})$. $K_9$: the auxiliary graph on triangles has $O(\\min(n^3,m^{3/2}))$ vertices, giving $O(n^7)$ or $O(m^{7/2})$. $K_{10}$: $O(n^8)$ or $O(m^4)$.",
 "$K_6$: $(n^2)^{7/3}=n^{4.667}$, and the auxiliary graph has at most $m^2$ edges, so construction is not dominant. $K_9$: the number of triangles is $O(m^{3/2})$ and they can be listed combinatorially in $O(m^{3/2})$; $(m^{3/2})^{7/3}=m^{7/2}$, and Theorem 4 with $k=9$ gives $n^7$. $K_{10}$: Theorem 4 with $k=3\\cdot3+1$ gives $n^{(70+2)/9}=n^8$. For the $m^4$ bound, the paper gives no derivation (error_potential lead), so I reconstructed one: for each $v$, run the $K_9$ algorithm on $G[N(v)]$ with $m_v$ edges. Then $\\sum_v m_v^{7/2}\\le(\\max m_v)^{5/2}\\sum_v m_v\\le m^{5/2}\\cdot O(m^{3/2})=O(m^4)$, because $\\sum_v m_v=3\\#\\text{triangles}=O(m^{3/2})$. The bound holds. On 'n^{14/3} vs n^{4.667}': these are equal after rounding. The previous FMM bounds quoted ($n^{4.751}$, $m^{2.372}$) are literature claims I did not check. 'Match or surpass' for $K_{10}$ at $n^8$ against the rectangular-MM bound ($\\approx n^{\\omega(3,3,4)}$, slightly below 8) is a loose literature comparison, not a mathematical error.",
 "K6 reduction to triangle in edge graph with m vertices: OK; m^{7/3} <= n^{14/3}: OK; K9 n^7, m^{7/2}: OK; K10 n^8 via Thm 4: OK; K10 m^4: GAP (not derived in paper; standard derivation above works).",
 "Simple graph, $m\\le n^2$.",
 "Consistent with the Theorem 4 (C32) exponents: $k=9\\Rightarrow7$, $k=10\\Rightarrow8$. " + cond,
 "unclear", "Algorithmic; the exponent arithmetic is trivially correct (see the C44 script).",
 ["checks/C44_clique_exps.py"],
 evidence="`K6: n^14/3`, `K9: n^7; m^7/2`, `K10: n^8`, `K10 via per-vertex K9 in N(v): m^4`."))
rv.append(R("C45", 0.65,
 "Given Chan's bound of $\\tilde O(T_3(n))$ for triangle detection in segment intersection graphs, where $T_3(m)$ is the time for triangle detection in an $m$-edge graph, Theorem 2's $T_3(m)=O(m^{4/3})$ gives $\\tilde O(n^{4/3})$.",
 "The FMM value $2\\omega/(\\omega+1)=1.4069$ matches the stated $n^{1.407}$. Substituting $T_3(m)=m^{4/3}$ gives $\\tilde O(n^{4/3})$. Using a randomized black box: Chan's reduction makes at most polynomially many oracle calls. Since the error is one-sided and can be amplified to $1/\\mathrm{poly}$ at an $O(\\log n)$ cost (as the paper does in Theorem 3 and Theorem 5), the union bound keeps the total error small, and the log factor is absorbed by $\\tilde O$. $m^{4/3}$ is superadditive (convex), so the usual requirement on $T_3$ for summing over subproblems holds. Wording slip: 'Replacing the BMM algorithm with that in Theorem 2' — Theorem 2 is a triangle-detection algorithm, not a BMM algorithm. The intended black box is clear from the definition of $T_3$, so this is not a mathematical defect.",
 "substitution T_3(m)=O(m^{4/3}): OK given C07 and Chan's statement as quoted; randomized black box: GAP (amplification needed, standard).",
 "Chan's [15] statement is taken as quoted; I could not check it against the source.", cond,
 "unclear", "Black-box citation; nothing to formalize beyond the substitution.", [],
 evidence="$2\\cdot2.372/3.372=1.40688$ (C44 script output)."))
json.dump({"reviews": rv}, open(D + "/audit/adversary_adv5.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok", len(rv))
