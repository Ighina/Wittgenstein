import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper = open('../paper.md', encoding='utf-8').read()
q5 = "If Bxₖ₊₁ is not acyclic, by Lemma 3.3 we can find a subset of Bxₖ₊₁ inducing a acyclic bipod such that p₁ and p₂ are connected via a path through that bipod."
assert q5 in paper
R = []


def rev(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, alternate_readings=[],
                new_claim_suggested=None)
    base.update(k)
    R.append(base)


rev(claim_id="C01", confidence=0.9, checks=["checks/C01_sperner_k.py", "checks/C02_parity.py"],
    evidence="Random Delaunay triangulations (hull = outer face, hull cut into k non-empty contiguous arcs, interior coloured arbitrarily), k = 3,4,5, hull sizes k, k+1, 8, with 0/1/3/10 interior points, 200 trials each: `failures=0` in every configuration. If an arc may be empty (k = 3, $P_3=\\emptyset$, pentagon coloured 1,1,2,2,2) the conclusion fails 50/50. But 'P_i is a path' is naturally read as non-empty, and with every P_i non-empty the outer face has exactly one 1-2 edge.",
    passes={"restate": "G internally triangulated plane graph, outer face a simple cycle split cyclically into non-empty monochromatic paths P_1..P_k (colour i), k >= 3; then some inner triangle has colours 1, 2 and a third colour outside {1,2}.",
            "attack": "k = 2 is excluded by k >= 3 (the outer face would have two 1-2 edges). Empty P_i: fails (k=3, P_3 empty), excluded under the natural reading 'path' = non-empty. Small and random triangulations: no failure.",
            "proof_steps": "dual graph / E12 setup OK; deg12(v0*) = 1 OK (C02); handshake parity OK; deg12 <= 3 for triangles OK; deg12 = 3 impossible OK; deg12 = 1 => t3 not in {1,2} OK (the text writes deg12(t1*) for deg12(v1*), a notation slip).",
            "hypothesis_ledger": "k >= 3 is used for deg12(v0*) = 1; internal triangulation is used for deg12 <= 3 and for the dual faces being triangles; non-emptiness of P_i is implicit and needed.",
            "cross_statement": "Consistent with C02. Applied in the quadrangular step (k = 4), the lemma gives colours 1 and 2 adjacent, not 1 and 3. That concerns C08, not this lemma."},
    alternate_readings=["P_i allowed empty: false (k=3, P_3 empty). P_i non-empty (natural reading): true."],
    prover_hint="prove", prover_note="Standard Sperner parity on the dual; formalise with P_i non-empty stated explicitly.")

rev(claim_id="C02", confidence=0.92, checks=["checks/C02_parity.py"],
    evidence="Exhaustive: for k = 3..6 and every arc-size vector in {1,2,3}^k, the outer cycle has exactly one 1-2 edge (0 exceptions). k = 2 gives 2, and k = 3 with an empty P_3 gives 2. All 3-colourings of a triangle: deg12 in {0,1,2}, and odd deg12 => colours {1,2,c} with c not in {1,2}.",
    passes={"restate": "deg12(v0*) = 1; the sum of deg12 over the dual is even (handshake on the dual subgraph E*12, multi-edges allowed); hence some inner face has odd deg12, which is <= 3, so it is in {1,3}.",
            "attack": "Multi-edges in the dual do not affect handshake parity. Loops cannot occur, since an internally triangulated graph with a simple outer cycle has no bridges. The only failures are empty P_i and k = 2.",
            "proof_steps": "all OK",
            "hypothesis_ledger": "k >= 3 and non-empty P_i give exactly one boundary 1-2 edge.",
            "cross_statement": "Matches C01."},
    prover_hint="prove", prover_note="Count the 1-2 edges of a cyclic word with k >= 3 non-empty blocks; handshake lemma.")

rev(claim_id="C03", confidence=0.85, checks=["checks/C04_lexmax.py"],
    evidence="Under Definition 3.2 (u_i, v_i in L_i; root edge (u_{s_u}, v_{s_v}) between the shallowest vertices), choose the cross edge (u_i, v_j) with (i, j) lexicographically maximal and keep the suffixes. The result is a bipod whose root edge (u_i, v_j) joins the shallowest ends of the suffixes, and by C04 (exhaustive check, 66062 relations) it is the only cross edge. Inside each vertical path the only edges are consecutive ones (BFS edges join layers differing by <= 1). So G' is two paths plus one edge, a tree. If P_2 is empty, G is a path and G' = G.",
    passes={"restate": "G a Def-3.2 bipod with paths P1, P2; there are i >= s_u, j >= s_v such that G[u_i..u_{t_u}, v_j..v_{t_v}] is a non-empty acyclic bipod.",
            "attack": "P2 empty, single-vertex paths, K_{2,2} between consecutive layers: all fine. If both paths were empty G would be empty and have no non-empty G'; 'graph' excludes this degenerate case.",
            "proof_steps": "P2 = empty case OK; existence of (u_i,v_j) OK (root edge); P1 of G' OK; P2 of G' OK (root edge at the shallow ends of the suffixes, as Def 3.2 requires); uniqueness of the cross edge OK (C04); acyclicity OK (needs that a vertical path has no chords, which follows from the BFS layering but is not stated).",
            "hypothesis_ledger": "Def 3.2 P2b (root edge) is used for existence; the BFS property |layer difference| <= 1 is used implicitly for the absence of chords.",
            "cross_statement": "The lemma is correct for Definition 3.2's orientation (root edge at the shallow end). Its use at l. 198 (C05) has the opposite orientation and does not give what is needed there; reported on C05."},
    prover_hint="prove", prover_note="Lexicographic max of the cross pairs; keep suffixes; a tree is two paths plus one edge.")

rev(claim_id="C04", confidence=0.95, checks=["checks/C04_lexmax.py"],
    evidence="Brute force over all non-empty relations R on [n]x[n], n <= 4 (66062 relations): with i = the largest first coordinate and j = the largest second coordinate among pairs with first coordinate i, (i,j) is the only pair with a >= i, b >= j. Proof: a >= i forces a = i by maximality of i, and then b >= j forces b = j.",
    passes={"restate": "Lexicographic maximality gives uniqueness in the upper-right quadrant.",
            "attack": "No attack succeeds; exhaustive check.", "proof_steps": "OK",
            "hypothesis_ledger": "R non-empty (supplied by Def 3.2 P2b).",
            "cross_statement": "Correct as a fact about indices; the orientation issue is in C05."},
    prover_hint="prove", prover_note="Two-line order argument (le_antisymm on both coordinates).")

rev(claim_id="C05", outcome="PROOF_DEFECT", error_detected=True, confidence=0.78, severity="minor",
    category="Misapplied result",
    defect_location="proof of Theorem 3.4, iterative step, triangular case (l. 197-198)",
    exact_quote=q5, checks=["checks/C05_orientation.py"],
    evidence=("In the iterative step P_1 (resp. P_2) is the BFS-tree path from v_1 up to p_1 in B_{x1} (resp. from v_2 up to p_2). After p_1 and p_2 are removed, the joining edge (v_1, v_2) sits at the **deepest** ends of the two paths. Definition 3.2 (u_i, v_i in L_i; P2b: $(u_{s_u}, v_{s_v}) \\in E$) puts the root edge at the **shallowest** ends. Lemma 3.3 keeps the deep **suffixes** $(u_i..u_{t_u}), (v_j..v_{t_v})$ with $i$, $j$ maximal. Two consequences follow.\n\n"
              "1. At l. 197 the paper claims that $B_{x_{k+1}}$ is a bipod, but checks only verticality and $|L_i| \\le 2$. P2b requires the two shallowest vertices (the children of p_1 and p_2) to be adjacent, and nothing guarantees that.\n"
              "2. When P2b does hold, the output of Lemma 3.3 need not touch p_1 or p_2. Witness (a triangulated ladder): p_1,p_2 in layer 0, a,b in layer 1, v_1,v_2 in layer 2; T-edges p_1a, av_1, p_2b, bv_2; further edges ab, v_1v_2, p_1p_2, p_1b, av_2. Claim 3.5 may return the edge (v_1,v_2). Then B = {a,v_1,b,v_2} is a Def-3.2 bipod with root edge (a,b), and it contains a cycle. Script output: `cross pairs R = [(1, 1), (1, 2), (2, 2)]  Lemma 3.3 picks (i,j) = (2, 2)  G' = ['v1', 'v2']` / `G' adjacent to p1 (B_x1)? False   to p2 (B_x2)? False` / dropped `['a', 'b']`.\n\n"
              "So the acyclic sub-bipod that Lemma 3.3 supplies is {v_1, v_2}, which has no edge to B_{x1} or B_{x2}. The sentence's conclusion, that p_1 and p_2 are joined through the bipod, does not follow, and neither does the later claim that P_1 ∪ P_2 cuts C_f into the two regions used for C_{t_{k+1}}.\n\n"
              "Repair: use the mirrored choice (i, j minimal, keep the shallow prefixes). That gives {a, b}, which is adjacent to both p_1 and p_2, but its root edge is then at the deep end, which contradicts Definition 3.2's orientation and the root edge (u_s, v_σ) that Claim 4.10 assumes. Alternatively, choose the shallowest bichromatic edge. Either way, Definition 3.2, Lemma 3.3 and Claim 4.10 have to be re-oriented consistently. The theorem itself is likely to survive this local repair."),
    counterexample="Triangulated ladder: p1,p2 (layer 0), a,b (layer 1), v1,v2 (layer 2), with edges p1a, av1, p2b, bv2, ab, v1v2, p1p2, p1b, av2. Claim 3.5 returns the edge (v1,v2). Lemma 3.3 then yields G' = {v1,v2}, which is not adjacent to p1 or p2.",
    passes={"restate": "If B_{x_{k+1}} = (P_1 - p_1) ∪ (P_2 - p_2) is not acyclic, Lemma 3.3 gives an acyclic sub-bipod through which p_1 and p_2 remain connected.",
            "attack": "Ladder witness above (computed): the suffix output of Lemma 3.3 loses every vertex adjacent to p_1 and p_2.",
            "proof_steps": "B consists of vertical paths: OK. 'B is a bipod': GAP/WRONG (P2b is not checked and the orientation is reversed). Application of Lemma 3.3: WRONG (the lemma outputs deep suffixes; what is needed is the shallow prefixes). The I3.4.2 conclusion with connectivity to p_1, p_2: does not follow.",
            "hypothesis_ledger": "The hypothesis of Lemma 3.3, 'bipod as in Def 3.2' (root at the shallow ends), is not established for B. The conclusion of Lemma 3.3 says nothing about adjacency to B_{x1} or B_{x2}.",
            "cross_statement": "Def 3.2 and Lemma 3.3 put the root edge at the shallow end, l. 197-198 has the joining edge at the deep end, and Claim 4.10 assumes the root edge (u_s, v_σ). The three are not oriented consistently."},
    alternate_readings=["If 'bipod' is read orientation-free (root edge at either end), B is a bipod with root (v_1,v_2) at the deep end. Lemma 3.3 as stated (suffixes, i, j >= s) still returns a deep part, so the mirrored lemma would be needed. Under neither reading does the cited Lemma 3.3 give connectivity to p_1 and p_2."],
    prover_hint="refute",
    prover_note="Ladder witness: the suffix construction of Lemma 3.3 yields {v1,v2}, which is not adjacent to p1 or p2; the step holds only with the mirrored (prefix) lemma.",
    new_claim_suggested="Mirrored Lemma 3.3: if two vertical paths hanging below p_1 and p_2 are joined at their deep ends, choosing the cross edge with (i, j) lexicographically minimal and keeping the prefixes gives an acyclic sub-bipod adjacent to p_1 and p_2 (with its root edge at the deep end).")

rev(claim_id="C07", confidence=0.68, checks=[],
    evidence=("The claim is true, but one step of the written proof is garbled. Suppose no bichromatic edge has an endpoint inside C_f, and let K be a component of the unassigned colour-1 vertices V_1. Then N(K) ⊆ B_{x1}. Since G is triangulated, the boundary of the union of faces incident to K consists only of edges between vertices of N(K), and this union contains K in its interior. Hence G[N(K)] separates K from the outer face. A plane drawing of a forest does not separate the plane, so G[N(K)] ⊆ G[B_{x1}] contains a cycle. This contradicts I3.4.2 (B_{x1} induces an acyclic bipod).\n\n"
              "The paper's version ('there exists a single edge (u′, v′) separating the vertices of V1 ... This is only possible if both u′, v′ ∈ Bx₁. But then, Bx₁ is not acyclic') is wrong as literally written. A single edge separates nothing in a simple triangulation, and one edge inside B_{x1} is not a cycle. The intended conclusion still holds by the standard argument above, so this is a fillable GAP, not a finding."),
    passes={"restate": "Triangular face f with an unassigned vertex inside C_f: there is an edge (u,v) with u inside C_f and χ(u) ≠ χ(v).",
            "attack": "Tried a component K adjacent to only one vertex or one edge of B_{x1}: impossible in a simple triangulation (minimum degree 3, 3-connected). No counterexample.",
            "proof_steps": "V_1 non-empty w.l.o.g.: OK. Neighbours of V_1 lie in V_1 ∪ B_{x1}: OK (needs that no assigned vertex lies strictly inside C_f, which follows from I3.4.5). 'Single separating edge': GAP (misstated). 'Then B_{x1} is not acyclic': GAP (needs the separating-cycle argument). The contradiction is OK after the repair.",
            "hypothesis_ledger": "Uses I3.4.2 (acyclic bags), G triangulated, and I3.4.5 for the colouring. Acyclicity of B_{x1} must mean that the induced subgraph G[B_{x1}] is a forest.",
            "cross_statement": "Consistent with the invariants of Theorem 3.4 as far as they are stated in the text (the I3.4.x statements are in images)."},
    prover_hint="prove",
    prover_note="The link of a component K of V_1 is a separating closed walk in G[B_x1]; a plane forest does not separate the plane, so G[B_x1] has a cycle.")

for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper
json.dump({"reviews": R}, open('audit/adversary_A.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("written", len(R))
