import json, os
here = os.path.dirname(os.path.abspath(__file__))
audit = os.path.join(here, '..', 'audit')
paper = open(os.path.join(here, '..', '..', 'paper.md'), encoding='utf8').read()
q15 = "Let $d$ be chosen maximally so that $L_d \\neq \\emptyset$ and let $P = (p_1, p_2, \\ldots, p_d)$"
assert q15 in paper
R = []


def rv(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, checks=[], alternate_readings=[],
                new_claim_suggested=None)
    base.update(k)
    R.append(base)


rv(claim_id="C14", confidence=0.9, checks=["checks/C14_C15_product.py"],
   evidence="Map $v\\in B_x\\cap L_i\\mapsto ((v_{j(v)},p_i),x)$ with $j$ an injective index inside $B_x\\cap L_i$ ($\\le\\ell$ values). Intra-bag edges: same layer gives distinct $K_\\ell$ coordinates, same $p_i$, same $x$, hence adjacent; consecutive layers give $p_i\\sim p_{i+1}$ with the $K_\\ell$ coordinate equal or adjacent, hence adjacent. Inter-bag edges need $x\\sim y$ in $H$ and $|i-i'|\\le1$, which the BFS layering guarantees. Brute check over random connected graphs and random partitions with $|P|=d+1$: `Lemma 3.7 map with |P| = d+1: failures = 0`. The statement is true; the only defect is the path's index range in the proof (reported on C15).",
   passes={"restate": "G finite and connected (a BFS layering partitions V), (H,B) an H-partition with |B_x ∩ L_i| <= l. Then G is isomorphic to a subgraph of K_l ⊠ P ⊠ H for some path P.",
           "attack": "l=0, single vertex, disconnected G (excluded: a BFS layering that partitions V forces connectivity). Random instances: no failure with |P|=d+1.",
           "proof_steps": "P definition WRONG by off-by-one (minor, on C15); intra-layer clique OK; consecutive-layer complete bipartite OK; inter-bag OK; injectivity of the map implicit but OK (width <= l).",
           "hypothesis_ledger": "layered width l -> injective K_l coordinate; BFS layering -> edges span <= 1 layer; H-partition -> inter-bag edges map to H edges. All used.",
           "cross_statement": "Matches the DJMMUW observation; consistent with its use in C16. K_l written as (V_l, V_l x V_l) includes loops (notation only)."},
   prover_hint="prove",
   prover_note="Explicit embedding v -> (index in bag-layer, dist r v, bag v) into K_l ⊠ pathGraph (d+1) ⊠ H; edges via dist difference <= 1.")

rv(claim_id="C15", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
   category="Sign/Arithmetic error",
   defect_location="Proof of Lemma 3.7, first sentence (l. 255) vs. index range used at l. 257",
   exact_quote=q15, checks=["checks/C14_C15_product.py"],
   evidence="With $d$ maximal such that $L_d\\neq\\emptyset$ there are $d+1$ non-empty layers $L_0,\\dots,L_d$, but $P=(p_1,\\dots,p_d)$ has only $d$ vertices; the next paragraph (l. 257) uses $p_i$ for $i\\in\\{0,\\dots,d\\}$, so $p_0$ does not exist. For a single-vertex $G$ ($d=0$) $P$ is empty and $K_\\ell\\boxtimes P\\boxtimes H$ has no vertices. Script: `single vertex, |P|=d=0 as in proof's P=(p_1..p_d): layer index out of path (d=0, |P|=0)`; `path 0-1-2 rooted at 0 (d=2), |P|=d=2: layer index out of path (d=2, |P|=2)`. Repair: $P=(p_0,\\dots,p_d)$. Lemma 3.7 itself survives.",
   counterexample="G a single vertex (d=0): P=(p_1,...,p_0) is empty, so the stated construction has no target vertex. Likewise any G with d>=1 has layer L_0 mapped to the nonexistent p_0.",
   passes={"restate": "Bookkeeping step: P must have one vertex per BFS layer 0..d.",
           "attack": "d=0 and d=2 instances: the construction runs out of path vertices.",
           "proof_steps": "P=(p_1..p_d) WRONG (d vertices for d+1 layers); later steps use p_0..p_d.",
           "hypothesis_ledger": "n/a",
           "cross_statement": "Inconsistent with the l. 257 index range i in {0,...,d}."},
   alternate_readings=["If the layers were indexed from 1 the definition would be consistent, but the paper fixes L=(L_0,L_1,...) and l. 257 uses i in {0,...,d}."],
   prover_hint="refute",
   prover_note="As literally stated (|P|=d) the embedding fails for d=0; with |P|=d+1 the argument is correct.")

rv(claim_id="C16", confidence=0.85,
   evidence="Theorem 1.2 gives an H-partition of layered width 2 with $H\\subseteq H'$, $H'$ a planar quasi-4-tree; Lemma 3.7 gives $G\\subseteq K_2\\boxtimes P\\boxtimes H\\subseteq K_2\\boxtimes P\\boxtimes H'$ (the strong product is monotone under subgraphs). If Theorem 1.2's layering is the BFS layering of a triangulated supergraph $G^+$ (C13 lead) rather than of $G$, apply Lemma 3.7 to $G^+$ and use $G\\subseteq G^+$; the conclusion is unchanged. The abstract's 'planar subgraph of a 4-tree' is consistent because tw <= 4 (C37).",
   passes={"restate": "Every planar G is a subgraph of K_2 ⊠ P ⊠ H for some path P and some planar quasi-4-tree H.",
           "attack": "Disconnected G: triangulation connects it; small G fine.",
           "proof_steps": "Thm 1.2 + Lemma 3.7 OK; replacing H by the quasi-4-tree containing it OK (unstated, trivial monotonicity).",
           "hypothesis_ledger": "Lemma 3.7 needs a BFS layering of the partitioned graph: holds for G^+.",
           "cross_statement": "Depends on C13 being correct (not reviewed here); the C15 off-by-one does not affect the statement."},
   prover_hint="unclear",
   prover_note="Planarity not formalisable here; informally compose Thm 1.2 with Lemma 3.7 on the triangulated supergraph and use monotonicity of the strong product.")

rv(claim_id="C25", confidence=0.85, checks=["checks/C26_C25_arith.py"],
   evidence="Matches Lemma 8 of Dujmović et al. [16]: $qn(G)\\le 3\\ell\\,qn(H)+\\lfloor 3\\ell/2\\rfloor$. Consistency check: $\\ell=3$, $qn(H)\\le5$ (planar treewidth-3) gives 49, matching the paper's l. 27 ('at most 49'). Script: `C25 sanity vs [16]: l=3,qn(H)=5 -> 49`. No proof given (cited).",
   passes={"restate": "H-partition of layered width l w.r.t. a BFS layering implies qn(G) <= 3 l qn(H) + floor(3l/2).",
           "attack": "l=1 with H a single vertex: G has one vertex per layer and span-1 edges, so it is a path with qn <= 1, below the bound 3*1*0 + 1 = 1; consistent.",
           "proof_steps": "cited; none",
           "hypothesis_ledger": "[16] needs only a layering whose edges span <= 1 layer; BFS provides it.",
           "cross_statement": "The 49 bound at l. 27 is consistent."},
   prover_hint="unclear",
   prover_note="Cited result; consistent with [16] Lemma 8 and with the 49 bound.")

rv(claim_id="C26", confidence=0.92, checks=["checks/C26_C25_arith.py"],
   evidence="$3\\cdot2\\cdot6+\\lfloor 6/2\\rfloor=36+3=39$. Script: `C26: l=2,qn(H)=6 -> 39`. qn is monotone under subgraphs, so H a subgraph of a quasi-4-tree has qn <= 6, and G a subgraph of the triangulated graph gives qn(G) <= qn(G^+).",
   passes={"restate": "Lemma 4.8 with l=2 and qn(H) <= 6 gives 39.",
           "attack": "arithmetic recomputed.",
           "proof_steps": "OK",
           "hypothesis_ledger": "needs qn monotone under subgraphs (standard).",
           "cross_statement": "Theorem 4.9 improves this to 38; consistent."},
   prover_hint="prove", prover_note="3*2*6 + 6/2 = 39 by norm_num / decide.")

rv(claim_id="C37", confidence=0.8, checks=["checks/C37_treewidth.py"],
   evidence="Tree-decomposition invariant: every face of the canonical embedding is contained in some bag. Base C3/C4: one bag. CR1/CR2 inserting v into face f: new bag $V(f)\\cup\\{v\\}$ (size <= 5) attached to the bag containing $V(f)$; every new face (triangles/quadrangles through v, including the leftover quadrangle $t_1 v t_2 t_3$, or $q_1q_2q_3v$ and $q_3q_4q_1v$) lies in that bag. Hence width <= 4. The hinted worry (the CR2 neighbours q1..q4 are not a clique, so an elimination argument fails) is refuted: the argument uses the face as a bag, not a clique. Script on 400 random quasi-4-trees: `max heuristic treewidth upper bound over 400 random planar quasi-4-trees: 4`. Planar 3-trees: base C3 plus CR1 with all three edges; proper since C4 is a quasi-4-tree but not a 3-tree.",
   passes={"restate": "Every planar quasi-4-tree has tw <= 4; planar 3-trees form a proper subclass of planar quasi-4-trees.",
           "attack": "random generation along the canonical embedding; heuristic tw always <= 4.",
           "proof_steps": "no proof ('easy to see'); the bag-per-face argument fills it.",
           "hypothesis_ledger": "needs faces to be faces of the construction (canonical) embedding.",
           "cross_statement": "Base cases BC1/BC2 are in an image; l. 97 confirms C3/C4. The proper-subclass part needs C3 (or K4) as a base case, which l. 97 indicates."},
   alternate_readings=["'face of G′' as a face of the canonical (incremental) embedding: the claim holds.",
                       "'face of G′' in an arbitrary planar embedding of G′: the bag-per-face invariant can fail and the claim is not established either way; l. 97 indicates the canonical reading is intended."],
   prover_hint="unclear",
   prover_note="Not formalisable here; informal proof: maintain a tree decomposition with a bag per face (size <= 4) and add the bag V(f) ∪ {v}.")

json.dump({"reviews": R}, open(os.path.join(audit, 'adversary_C.json'), 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)
print("written", len(R))
