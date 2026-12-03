import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
P = open(os.path.join(os.path.dirname(AUD), "paper.md"), encoding="utf-8").read()
q33 = "there exists a triangulated supergraph G* = (V, E ∪ E_T) of G and a BFS-tree T rooted at r inducing a BFS-layering L = (L_0, L_1, ...) of G* such that each edge of E_T is a intra-layer edge w.r.t. L."
q33p = "We add edge (q_2, q_4) to triangulate q, i.e. q_2, q_4 ∈ E_T."
for q in (q33, q33p):
    assert q in P, q

rev = []
rev.append(dict(
    claim_id="C33", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.75, severity="minor",
    category="Counterexample",
    defect_location="Lemma 5.1 statement (l. 430) and its proof (l. 434): per-face diagonal choice",
    exact_quote=q33,
    evidence=(
        "Read literally (simple graphs, $E\\cup E_T$ a set union, $G^*$ a simple triangulation), the lemma fails.\n\n"
        "Observation: if every $E_T$ edge is intra-layer w.r.t. the BFS layering of $G^*$, then a shortest path in $G^*$ "
        "never uses an $E_T$ edge, so the layering of $G^*$ equals that of $G$. Hence $E_T$ must consist of non-adjacent "
        "pairs at equal $d_G(r,\\cdot)$, and a simple triangulation needs $|E_T|=3n-6-|E|$.\n\n"
        "**$K_{2,3}$**, parts $\\{a,b\\}$, $\\{c_1,c_2,c_3\\}$, faces $(a,c_i,b,c_{i+1})$, outer face $(a,c_3,b,c_1)$, $r=c_1$: "
        "layers $c_1{:}0$, $a,b{:}1$, $c_2,c_3{:}2$. A triangulation needs $9-6=3$ new edges, but only 2 intra-layer "
        "non-adjacent pairs exist ($ab$, $c_2c_3$). The faces $(a,c_1,b,c_2)$ and $(a,c_3,b,c_1)$ both have pattern "
        "$(1,0,1,2)$, so $ab$ is the only intra-layer diagonal of either. The proof's rule adds $(q_2,q_4)=ab$ to both, "
        "which gives the same element of $E_T$ twice. **$C_4$** with $r=q_1$ fails the same way: it needs 2 edges, and "
        "$q_2q_4$ is the only intra-layer pair.\n\n"
        "Script output (checks/C33_simple_triangulation.py):\n```\n"
        "C4 layers {1: 0, 2: 1, 4: 1, 3: 2}\n  edges needed for a simple triangulation: 2 ; intra-layer non-adjacent pairs: [(2, 4)]\n  Lemma 5.1 (simple G*) possible? False\n"
        "K23 r=c1 layers {'c1': 0, 'b': 1, 'a': 1, 'c2': 2, 'c3': 2}\n  edges needed for a simple triangulation: 3 ; intra-layer non-adjacent pairs: [('a', 'b'), ('c2', 'c3')]\n"
        "  per-face intra-layer diagonals: [[('a', 'b')], [('a', 'b'), ('c2', 'c3')], [('a', 'b')]]\n  Lemma 5.1 (simple G*) possible? False\n"
        "K23 r=a ... Lemma 5.1 (simple G*) possible? True\n```\n"
        "The proof misses the case where two faces share the same opposite pair. This happens whenever two faces of pattern "
        "$(i,i+1,i+2,i+1)$ share their $L_{i+1}$ pair (a 2-separator). Repairs: allow parallel edges (each face gets its "
        "own copy, all faces become triangles), or first subdivide each face by a new vertex $w$ adjacent to $q_1,q_3$; "
        "this does not change distances and gives every face a private intra-layer diagonal through $w$. With either "
        "repair, Theorems 1.6 and 1.7 survive, provided Theorem 3.4 tolerates the repair."),
    missing_hypothesis=None, stated_elsewhere=None,
    counterexample="K_{2,3} with faces (a,c_i,b,c_{i+1}), outer face (a,c3,b,c1), r=c1; also C_4 with r=q1",
    checks=["checks/C33_simple_triangulation.py"],
    passes=dict(
        restate="For every quadrangulated plane G and r on the outer face there is a simple triangulated G*=(V,E∪E_T) with every E_T edge intra-layer for the BFS layering of G* from r.",
        attack="Counting: a simple triangulation needs 3n-6-|E| new edges; C4 and K_{2,3} rooted at a small-side vertex have too few intra-layer non-adjacent pairs.",
        proof_steps="BFS on G: OK | each face has q1∈L_i, q2,q4∈L_{i+1} (C34): OK | add (q2,q4) per face: WRONG when two faces force the same pair (the set union keeps one copy) | layering of G* = layering of G: OK (intra-layer edges never shorten distances; true but not stated) | outer face also triangulated: OK, same rule",
        hypothesis_ledger="bipartiteness of quadrangulations used for C34 (true); simplicity of G* implicit in the set notation, and violated",
        cross_statement="Theorems 1.6/1.7 apply Theorem 3.4 (stated for triangulated, presumably simple, G) to G*; a multigraph G* would need Theorem 3.4 for multigraphs."),
    alternate_readings=["Multigraph reading (parallel edges allowed, one diagonal per face): the lemma holds.",
                        "Simple-graph reading (E ∪ E_T set union, as written): false; counterexample above."],
    prover_hint="refute",
    prover_note="Simple-graph reading: C4 rooted at q1. K4 is the only simple triangulation on 4 vertices and needs q1q3, whose layers are 0 and 2.",
    new_claim_suggested=None))

rev.append(dict(
    claim_id="C34", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.92, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("A quadrangulation is bipartite, so every edge joins consecutive BFS layers. On a 4-cycle, let $q_1$ be a vertex of minimum layer $i$. "
              "Its two cycle neighbours are at layer $i+1$ (they cannot be at $i-1$ or $i$). Exhaustive check of all layer patterns in $\\{0..4\\}^4$ "
              "with consecutive differences exactly 1: `valid layer patterns 20 violations 0` (checks/C34_quad_layers.py). Also, $q_2,q_4$ are never "
              "adjacent, because they share a colour class, so the diagonal is a new edge."),
    missing_hypothesis=None,
    stated_elsewhere="bipartiteness: G is a quadrangulation (l. 430); inter-layer edges join consecutive layers (l. 121)",
    counterexample=None, checks=["checks/C34_quad_layers.py"],
    passes=dict(restate="For each 4-face q of a quadrangulation with BFS layering, after relabelling q1∈L_i and q2,q4∈L_{i+1}.",
                attack="all 20 patterns enumerated", proof_steps="min-layer vertex choice: OK",
                hypothesis_ledger="bipartite (quadrangulation): used, holds",
                cross_statement="the step is correct per face; the defect in C33 is the global duplicate-pair issue, not this step"),
    alternate_readings=[], prover_hint="prove",
    prover_note="Integer case analysis: take argmin; the neighbours differ by ±1 and cannot lie below the minimum.",
    new_claim_suggested=None))

rev.append(dict(
    claim_id="C35", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.65, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("The route is to quadrangulate G, triangulate by Lemma 5.1, apply Theorem 3.4 to $G^*$ with its BFS layering, and restrict the bags to $V(G)$. "
              "The quadrangulated supergraph $G'$ is bipartite, so all its edges join consecutive layers, and the layering of $G^*$ equals that of $G'$ because "
              "the $E_T$ edges are intra-layer. So $G$ has no intra-layer edges, and restricting the bags keeps an H-partition of layered width $\\le 2$ with the "
              "same $H$ (bags may become empty). Gaps: (i) this inherits the defect of Lemma 5.1 (C33). It is repairable because the quadrangulation is ours to "
              "choose: subdivide each face with a vertex adjacent to $q_1,q_3$ so that every face has a private intra-layer diagonal, or allow parallel edges. "
              "(ii) $L$ is a BFS layering of the supergraph, not of $G$ itself. Theorem 1.2 uses the same convention, so this is not a finding. (iii) The "
              "degenerate step of Theorem 3.4 adds dummy vertices $v_y$ whose edges may be intra-layer, but they are not in $G$, so this is harmless. The "
              "statement of Theorem 3.4 is in an image, so its exact hypotheses (simplicity) cannot be checked."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C33_simple_triangulation.py"],
    passes=dict(restate="Planar bipartite G admits an H-partition of layered width 2 w.r.t. some BFS layering (of a supergraph), with no G-edge intra-layer, and H ⊆ planar quasi-4-tree.",
                attack="small bipartite graphs: K_{2,3} works with r=a; the failure in C33 is avoided by choosing the root or subdividing faces",
                proof_steps="quadrangulate: OK (standard) | Lemma 5.1: GAP (C33 duplicate diagonals) | Thm 3.4 on G*: OK modulo its image-only statement | no intra-layer G-edges: OK (bipartite quadrangulation) | restriction: OK",
                hypothesis_ledger="Thm 3.4 needs G* triangulated with the root on the outer face: holds once Lemma 5.1 is repaired",
                cross_statement="depends on C33 (defective as stated, repairable) and C12"),
    alternate_readings=[], prover_hint="unclear",
    prover_note="Not formalisable here; the informal route is sound once Lemma 5.1 is repaired by subdividing faces.",
    new_claim_suggested=None))

rev.append(dict(
    claim_id="C36", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.68, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("Theorem 4.9 applied to $G^*$ with the Lemma 5.1 layering gives 38 queues. They are $Q^\\ell_b,Q^i_b$ plus "
              "$L^{s,\\ell}_h,F^{s,\\ell}_h,R^{s,\\ell}_h$ for $h=1..6$: $2+36=38$. The set $Q^*=L\\cup Q^\\ell_b$ has $12+1=13$ queues and holds only "
              "intra-layer edges (k=0 for L in Claim 4.12; $Q^\\ell_b$ holds intra-bag same-layer edges). Every edge of $G$ is inter-layer, because the "
              "quadrangulation is bipartite. So $G$ uses only the other $38-13=25$ queues. Restricting the vertex order to $V(G)$ keeps those queues free "
              "of nesting. Gaps: this inherits C33 (repairable), and the queue-assignment rules of Theorem 4.9 are in an image, so 'Q* contains only "
              "intra-layer edges' is taken from the l. 428 sentence."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
    passes=dict(restate="qn(G) ≤ 25 for planar bipartite G.",
                attack="arithmetic 38-13=25 and 12+1=13 check out; the queue count 2+6*6=38 is consistent",
                proof_steps="G* via Lemma 5.1: GAP (C33) | Thm 4.9 with Q*: OK | G-edges avoid Q*: OK | delete Q* and the extra vertices: OK",
                hypothesis_ledger="Thm 4.9 needs a triangulated embedded G* with the BFS root on the outer face: holds after the repair",
                cross_statement="consistent with C27 (Thm 4.9) and C35"),
    alternate_readings=[], prover_hint="unclear",
    prover_note="The counting part (38-13=25, |Q*|=13) is trivially provable; the structural part is not formalisable here.",
    new_claim_suggested=None))

json.dump({"reviews": rev}, open(os.path.join(AUD, "audit", "adversary_F.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("ok")
