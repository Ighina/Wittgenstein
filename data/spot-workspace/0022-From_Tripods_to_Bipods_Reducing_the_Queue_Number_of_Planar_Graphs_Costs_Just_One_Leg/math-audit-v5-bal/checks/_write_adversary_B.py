import json
paper=open(r'C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0022-From_Tripods_to_Bipods_Reducing_the_Queue_Number_of_Planar_Graphs_Costs_Just_One_Leg\paper.md',encoding='utf-8').read()
Q06="We first observe that Bxₖ₊₁ is a bipod. To this end, observe that each of the paths P₁ and P₂ contains at most one vertex of BFS-layer Li, i.e. they are a vertical path and Bxₖ₊₁ is a bipod."
Q08=r"By Lemma 3.3, we can further assume \( B_{x_{k+1}} \) to induce an acyclic bipod as otherwise we can select a subset of \( B_{x_{k+1}} \) that fulfills this property. In particular, such an acyclic bipod still induces a path that can be extended by \( p_1 \) and \( p_3 \) to obtain a path connecting \( p_1 \) and \( p_3 \)."
for q in (Q06,Q08): assert q in paper
ORIENT_OUT="""```
Def 3.2(b): (u_{s_u},v_{s_v}) = (('u', 1), ('v', 1)) in E? False
Lemma 3.3 literal: i=3 j=3  G' = [('u', 3), ('v', 3)]
G' contains child of p1 (u_1)? False  child of p3 (v_1)? False
repaired (prefixes up to shallowest cross edge): G' = [('u', 1), ('u', 2), ('v', 1), ('v', 2)] contains u_1,v_1: True
```"""
R=[]
R.append(dict(claim_id="C06",outcome="PROOF_DEFECT",error_detected=True,confidence=0.72,severity="minor",
 category="Cross-statement inconsistency",
 defect_location="proof of Theorem 3.4, triangular case (l. 197): the claim that B_{x_{k+1}} is a bipod",
 exact_quote=Q06,
 evidence=("Definition 3.2 (l. 153) indexes paths by layer ($u_i\\in L_i$, $P_1=(u_{s_u},\\dots,u_{t_u})$) and requires in P2b that the **shallowest** vertices be adjacent: $(u_{s_u},v_{s_v})\\in E$. "
  "In the triangular step the bag is $(P_1\\setminus p_1)\\cup(P_2\\setminus p_2)$ where $P_1,P_2$ are $T$-paths going **down** from $p_1\\in B_{x_1}$, $p_2\\in B_{x_2}$ to the endpoints of the found edge $(v_1,v_2)$; the joining edge is at the **deepest** end. "
  "The proof checks only that each path has one vertex per layer (P1) and never checks P2b, which in general fails: the shallowest vertices (children of $p_1$, $p_2$) need not be adjacent. "
  "Witness (checks/C08_lemma33_orientation.py, same shape): paths $u_1u_2u_3$, $v_1v_2v_3$ with joining edge $u_3v_3$; output `Def 3.2(b): ... in E? False`. "
  "The next line (l. 198, claim C05) then applies Lemma 3.3, whose statement and proof are built for the shallow-edge orientation (keep deep suffixes from the deepest cross edge) and so, applied here, keeps only deep ends and loses the connection to $p_1,p_2$. "
  "Repair: put the joining edge at $(u_{t_u},v_{t_v})$ in Def. 3.2 and keep prefixes up to the shallowest cross edge in Lemma 3.3; then the construction works (repaired output below). Theorem survives with a local repair. "
  "Typos, not findings: 'path P₂ ... between x₂ and p₂' should read $v_2$; in the e₃ case only $C_{f_1}$ is assigned, $C_{f_2}=C_2$ is omitted. "
  "Several e₃ edges: splitting $C_4$ along any one of them still yields two cycles covering the region, so no unassigned vertex is lost.\n\n"+ORIENT_OUT),
 missing_hypothesis=None,stated_elsewhere=None,
 counterexample="Bag (P1\\p1)∪(P2\\p2) with P1\\p1 = u1u2u3, P2\\p2 = v1v2v3 (u_i,v_i ∈ L_i), joining edge u3v3 at depth 3 only: (u1,v1) ∉ E, so Def. 3.2(b) fails.",
 checks=["checks/C08_lemma33_orientation.py"],
 passes=dict(
  restate="Triangular face f=(x1,x2,x3) of H with an unassigned vertex in C_f: colour by T-subtree roots; Claim 3.5 gives bichromatic edge (v1,v2), v1 unassigned; B = T-paths v1->p1, v2->p2 minus p1,p2 is a (after Lemma 3.3: acyclic) bipod; add x_{k+1} by CR1 adjacent to x1,x2 (and x3 if an edge to B_x3); new faces t_{k+1} and q_{k+1} or f1,f2; invariants kept.",
  attack="P1\\p1, P2\\p2 are disjoint (T-paths with different first exit vertex) and strictly inside C_f; <=2 vertices per layer OK; N(B) is contained in unassigned ∪ B_x1 ∪ B_x2 ∪ B_x3, so H-edges x_{k+1}x1, x2, (x3) suffice. Orientation of the joining edge contradicts Def 3.2(b).",
  proof_steps="Claim 3.5 use OK | P1 length >=1 OK | P1,P2 vertical OK | 'B is a bipod' WRONG vs Def 3.2(b) (fixable) | Lemma 3.3 application (C05) WRONG orientation | CR1 OK | faces t_{k+1}, q_{k+1}/f1,f2 OK (C_{f2} omitted) | I3.4.5 update OK",
  hypothesis_ledger="I3.4.2 (acyclic bags) used in Claim 3.5; I3.4.5 used for colouring and T-paths; I3.4.3/4/6 statements lost (images), taken on trust.",
  cross_statement="Def 3.2 + Lemma 3.3 (shallow joining edge, deep suffixes) vs Theorem 3.4 bags (deep joining edge, need shallow prefixes to reach p1,p2): inconsistent."),
 alternate_readings=["Reading Def 3.2(b) as (u_{t_u},v_{t_v}) and Lemma 3.3 with prefixes (P1'=(u_{s_u},...,u_i), i,j minimal): the step is correct; the defect is the mismatch with the text as written."],
 prover_hint="unclear",prover_note="Not formalisable (plane embeddings); informally true after flipping the orientation in Def 3.2(b)/Lemma 3.3.",
 new_claim_suggested=None))
R.append(dict(claim_id="C08",outcome="PROOF_DEFECT",error_detected=True,confidence=0.75,severity="minor",
 category="Misapplied result",
 defect_location="proof of Theorem 3.4, quadrangular case (l. 208): application of Lemma 3.3",
 exact_quote=Q08,
 evidence=("The bag is $(P_1\\setminus p_1)\\cup(P_3\\setminus p_3)$ with $P_1$ the $T$-path from $p_1$ down to $t_1$ and $P_3$ from $p_3$ down to $t_3$; the edge $(t_1,t_3)$ joins the **deepest** vertices. "
  "(i) Lemma 3.3's hypothesis is Definition 3.2, whose P2b requires the **shallowest** vertices $(u_{s_u},v_{s_v})$ to be adjacent; this does not hold in general, so the bag is not a bipod as defined. "
  "(ii) Even granting it, Lemma 3.3's conclusion keeps suffixes $P_1'=(u_i,\\dots,u_{t_u})$, $P_3'=(v_j,\\dots,v_{t_v})$ with $i$ then $j$ maximal (proof, l. 165). Since $(t_1,t_3)=(u_{t_u},v_{t_v})\\in E$, $i=t_u$ and the sub-bipod contains only $t_1$ and a deep piece of $P_3$; it does not contain the child of $p_1$, so 'such an acyclic bipod still induces a path that can be extended by $p_1$ and $p_3$' does not follow. "
  "Script checks/C08_lemma33_orientation.py (paths $u_1u_2u_3$, $v_1v_2v_3$, edges $u_3v_3$ and $u_2v_2$, so the bag has a cycle and Lemma 3.3 is actually needed):\n\n"+ORIENT_OUT+
  "\n\nRepair: choose the **shallowest** cross edge and keep prefixes (repaired output), with Def. 3.2(b) moved to $(u_{t_u},v_{t_v})$. Then the path $p_1$-prefix-cross edge-prefix-$p_3$ exists and the step goes through; local repair, theorem survives. "
  "Further (typo-level, not counted): $e_2=(v_{k+1},v_2)$ is defined with $v_2\\in B_{x_3}$ (should be $B_{x_2}$), and $e_4$ is a verbatim copy of $e_2$ and connects to $x_2$ (should be $v_4\\in B_{x_4}$, connect to $x_4$); read literally, edges from $B_{x_{k+1}}$ to $B_{x_4}$ get no $H$-edge and the H-partition property fails. "
  "Lemma 3.1 gives colours $\\{1,2,c\\}$, $c\\in\\{3,4\\}$, hence an opposite pair (1,3) or (2,4): the 'w.l.o.g.' rotation to (1,3) is valid; when $E_{13}\\neq\\emptyset$ planarity forbids a $B_{x_2}$-$B_{x_4}$ edge inside $f$, so the rotation is compatible with the degenerate case."),
 missing_hypothesis=None,stated_elsewhere=None,
 counterexample="Bag paths u1u2u3 (below p1), v1v2v3 (below p3), edges u3v3=(t1,t3) and u2v2: literal Lemma 3.3 returns G'={u3,v3}, containing neither u1 (adjacent to p1) nor v1 (adjacent to p3).",
 checks=["checks/C08_lemma33_orientation.py"],
 passes=dict(
  restate="Quadrangular face f=(x1..x4) satisfying Assumption 3.6: colour by T-subtree roots; Lemma 3.1 (k=4) gives a triangle with t1 colour 1, t3 colour 3 (w.l.o.g.); not both in bags; bag from T-paths t1->p1, t3->p3 minus endpoints, reduced to an acyclic bipod by Lemma 3.3, still connecting p1 to p3; x_{k+1} added by CR2; faces C123/C143 split by e2/e4; invariants kept.",
  attack="w.l.o.g. colour rotation checked (valid). Lemma 3.3 applied in the opposite orientation: concrete failure computed.",
  proof_steps="Lemma 3.1 application OK (given I3.4.4) | w.l.o.g. (1,3) OK | t1 not in B_x1 or t3 not in B_x3 OK from Ass. 3.6 | P1,P3 vertical OK | 'B induces a bipod' WRONG vs Def 3.2(b) | Lemma 3.3 => path p1..p3 WRONG (suffix kept) | e2/e4 definitions typo | CR2 OK | faces OK | I3.4.5 OK",
  hypothesis_ledger="Assumption 3.6 (lost) used only for t1 not in B_x1 or t3 not in B_x3; I3.4.4 (lost) for Lemma 3.1 preconditions; I3.4.5 for T-paths.",
  cross_statement="Def 3.2/Lemma 3.3 orientation vs the bag built here: inconsistent (same mismatch as C05/C06)."),
 alternate_readings=["With Def 3.2(b) read as (u_{t_u},v_{t_v}) and Lemma 3.3 keeping prefixes from the shallowest cross edge, the step is correct."],
 prover_hint="unclear",prover_note="Combinatorial core is formalisable: for two vertical paths with a deep cross edge, the prefixes up to the shallowest cross edge induce a tree containing both top vertices; the literal suffix version is refuted by the 6-vertex witness.",
 new_claim_suggested="Lemma 3.3 orientation: for vertical paths u_1..u_a, v_1..v_b (u_i,v_i in L_i) with some cross edge, choosing i then j minimal with (u_i,v_j) in E, the prefixes induce an acyclic bipod containing u_1 and v_1 (prove); the paper's literal suffix version need not contain u_1 (refute)."))
R.append(dict(claim_id="C09",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.65,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("Walked the degenerate step. $E_{13}$ is crossing-free and splits $C_f$ into parts $P_1..P_p$; for a non-empty part the face on its side of each bounding $e_{13}$ is a triangle $t=(t_1,t_2,t_3)$; $t_2\\notin B_{x_1}\\cup B_{x_3}$ follows from acyclicity of the bags (a chord $t_1t_2$ would close a cycle in $B_{x_1}$) or else $P_i=t$ would be empty. "
  "Inserting $v_y$ into face $t$ keeps $G$ triangulated; BFS distances of old vertices are unchanged (a detour through $v_y$ joins two already-adjacent vertices). Each $y$ is a CR2 insertion into the current quadrangle $(x_1,\\cdot,x_3,\\cdot)$, so $H$ stays a planar quasi-4-tree. The faces $f_i=(x_1,y,x_3,y')$ (or with $x_2$/$x_4$ in place of one dummy) contain no $E_{13}$ edge and $v_y,v_{y'}$ are never adjacent, so in the next non-degenerate step Lemma 3.1 returns the pair $(x_1,x_3)$ or a pair through $t_2$, both of which work. "
  "Gaps / slips (not load-bearing): (a) the layer premise $i_2\\ge i_1,i_3$ attributed to I3.4.5 (see C10) is not visibly implied; harmless, since attaching $v_y$ to the minimum-layer vertex of $t$ works in all cases (checks/C10_layer_arith.py). (b) 'the two triangles ... must be disjoint' is false in general (they can share the apex $t_2$), but the conclusion $(v_y,v_{y'})\\notin E$ holds trivially because a dummy is adjacent only to its own triangle. (c) Typos: 'i = 1, 2' for 'i = 1'; 'i = k', 'k − 1' for $p$, $p-1$; $(t_2,v_y)$ referenced before $v_y$ is created; 'connect y' for $v_y$. (d) $G$ is augmented, so the partition produced is of a supergraph; deleting the singleton dummy bags leaves a valid H-partition of the original $G$ with $H$ a subgraph of a quasi-4-tree and the same BFS layering. Assumption 3.6 and the invariants are images; their content is inferred from use."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=["checks/C10_layer_arith.py"],
 passes=dict(restate="If a quadrangular face violates Assumption 3.6 (E13 nonempty), inserting a dummy v_y in the triangle next to each E13 edge bounding a non-empty part, with bag {v_y} and CR2 in H, preserves all invariants and yields faces f_i satisfying Assumption 3.6.",
  attack="Shared-apex triangles; t2 in B_x1; double-sided dummies on an e13 between two non-empty parts (resulting face has no unassigned vertex, never selected); distances after augmentation.",
  proof_steps="partition by E13 OK | triangle t exists OK | t2 location OK (needs acyclicity, unstated) | layering of v_y GAP (premise) | CR2 OK | I3.4.3/4 OK | 'triangles disjoint' WRONG but not load-bearing | Assumption 3.6 for f_i OK as far as reconstructible",
  hypothesis_ledger="Uses I3.4.2 (acyclic bags) implicitly for t2; I3.4.5 for layers (premise not implied as visible).",
  cross_statement="Consistent with C10 and with the non-degenerate quadrangular step."),
 alternate_readings=[],prover_hint="unclear",prover_note="Planar argument; only the layer arithmetic (C10) is formalisable and holds.",new_claim_suggested=None))
R.append(dict(claim_id="C10",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.85,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("Exhaustive check over layer triples (checks/C10_layer_arith.py):\n```\nunder paper premise: ok 16 bad 0\nwithout the i2>=i1 premise (only i1<=i3), failing triples (first 5): [(1, 0, 1), (2, 1, 2), (3, 2, 3), (4, 3, 4), (5, 4, 5)]\nfix (v_y at min+1) always respects layering: True\n```\n"
  "Under the stated premises ($|i_a-i_b|\\le1$, $i_2\\ge i_1,i_3$, $i_1\\le i_3$) the conclusion $i_2-1,i_3-1\\le i_1\\le i_2,i_3$ holds and all three edges at $v_y\\in L_{i_1+1}$ respect the layering; $i_1+1$ is $v_y$'s true BFS distance, so $T+(t_1,v_y)$ is a BFS tree. "
  "Gap: the premise $i_2\\ge i_1$ is attributed to Invariant I3.4.5 (statement lost); without it the step fails (e.g. layers (2,1,2)). The repair (attach $v_y$ to the minimum-layer vertex of $t$) is trivial and harmless because $v_y$ is immediately its own bag."),
 missing_hypothesis=None,stated_elsewhere="premise from Invariant I3.4.5 (image, not available as text)",counterexample=None,checks=["checks/C10_layer_arith.py"],
 passes=dict(restate="For integers i1,i2,i3 pairwise within 1 with i2>=i1, i2>=i3, i1<=i3: i1 = min, and |i_a - (i1+1)| <= 1 for a=1,2,3.",
  attack="All triples in 0..5 enumerated.",proof_steps="arithmetic OK | premise from I3.4.5 GAP",
  hypothesis_ledger="All premises used; i2>=i1 is essential.",cross_statement="Consistent with l. 121 (edges join equal or consecutive layers)."),
 alternate_readings=["'lowest layer' = smallest index (the only sensible reading)."],
 prover_hint="prove",prover_note="omega on the integer inequalities; state with the premise i2 >= i1 explicit.",new_claim_suggested=None))
R.append(dict(claim_id="C11",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.7,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("Each non-degenerate step assigns at least one original vertex ($|B|\\ge1$ because $v_1\\ne p_1$ / $t_1\\ne p_1$), so there are at most n of them. Faces are only refined; a degenerate step turns its face into faces $f_i$ satisfying Assumption 3.6 plus faces with no unassigned vertex (empty parts, slivers between two dummies on one $e_{13}$), which are never selected. Each non-degenerate step creates at most 2 quadrangles, so #degenerate <= 2 #non-degenerate and the iteration count is O(n). "
  "Dummy vertices are created in degenerate steps but assigned at once; the argument counts iterations, not the size of the augmented graph. "
  "Coverage: every unassigned vertex stays inside some $C_{f'}$ (with several $e_3$/$e_2$ edges, splitting along any one still covers the region). Sound modulo the individual steps (see C06, C08 for the repairable orientation defect)."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[],
 passes=dict(restate="The procedure ends after O(n) iterations with every vertex of G in a bag.",attack="Dummy growth; faces that might trigger repeated degenerate steps; unassigned vertices lost between parallel e3 edges.",
  proof_steps="non-degenerate progress OK | degenerate count bound OK | coverage OK",hypothesis_ledger="Relies on I3.4.5 to keep every unassigned vertex in some face.",cross_statement="Consistent with C06, C08, C09."),
 alternate_readings=[],prover_hint="unclear",prover_note="Potential-function argument; not formalisable without plane structures.",new_claim_suggested=None))
R.append(dict(claim_id="C12",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.55,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("The statement of Theorem 3.4 and of Invariants I3.4.1-I3.4.6 is in an image; the proof was reviewed against its inferred content (H-partition of a triangulated plane G into acyclic bipods, layered width 2 w.r.t. the BFS layering from a root on the outer face, H a planar quasi-4-tree). "
  "Initialisation, triangular, quadrangular and degenerate steps and termination were audited (C06, C08, C09, C10, C11). The only concrete defect is the orientation mismatch between Def. 3.2(b)/Lemma 3.3 (joining edge at the shallow end, keep deep suffixes) and the bags built in the proof (joining edge at the deep end, must keep shallow prefixes), reported on C06/C08 (and C05). It is repairable by flipping the orientation, so the theorem survives. "
  "Other remarks: the degenerate step augments $G$ with dummy vertices; the output is an H-partition of a supergraph, and deleting the singleton dummy bags gives one of $G$ with $H$ only a subgraph of a planar quasi-4-tree (BFS distances of original vertices are unchanged). If Theorem 3.4 claims $H$ itself is a planar quasi-4-tree for $G$, empty bags must be allowed. Colouring by 'subtree of T rooted at a vertex of $B_{x_i}$' is ambiguous for nested subtrees (e.g. root $r=v_1$); reading it as the first boundary vertex on the $T$-path to $r$ makes it well defined."),
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=["checks/C08_lemma33_orientation.py","checks/C10_layer_arith.py"],
 passes=dict(restate="(inferred) A triangulated plane G with BFS tree T rooted on the outer face has an H-partition into acyclic bipods (layered width 2) with H a planar quasi-4-tree satisfying I3.4.1-I3.4.6.",
  attack="Orientation of bipods; dummy vertices; nested-subtree colouring.",proof_steps="Init OK | triangular step minor WRONG (orientation) | quadrangular step minor WRONG (orientation) | degenerate OK | termination OK",
  hypothesis_ledger="Triangulated, embedded, root on outer face all used.",cross_statement="Def 3.2/Lemma 3.3 vs bag construction inconsistent (repairable)."),
 alternate_readings=["If Theorem 3.4 is about the augmented graph, no issue with dummies; if about G, H must be read as a subgraph of a quasi-4-tree or empty bags allowed."],
 prover_hint="unclear",prover_note="Not formalisable (statement lost, planar embeddings).",new_claim_suggested=None))
R.append(dict(claim_id="C13",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.6,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence=("Route: triangulate $G$ to $G^+$, apply Theorem 3.4, intersect bags with $V(G)$, drop empty bags; $H$ becomes a subgraph of a planar quasi-4-tree and every edge of $G$ is still intra-bag or between adjacent bags. "
  "Gap in 'not a loss of generality as we can augment our input graph' (l. 167): layered width is defined (l. 121) only w.r.t. a BFS-layering of $G$ itself. The layering inherited from $G^+$ is a layering of $G$ (edges within or between consecutive layers) but generally not $G$'s BFS layering (path r-a-b-c triangulated with edge rc moves c from layer 3 to 1), and the width-2 bound need not transfer to $G$'s own BFS layers. For disconnected $G$ no BFS layering in the sense of l. 121 exists at all. "
  "Under the standard reading of [16] (layered width w.r.t. some layering, here the BFS layering of a triangulated supergraph) the theorem follows, and that is all Theorems 1.3/1.5 need. Treated as a definitional gap, not a finding."),
 missing_hypothesis=None,stated_elsewhere="l. 167 (augmentation remark); l. 121 (definition of layered width)",counterexample=None,checks=[],
 passes=dict(restate="Every planar G has an H-partition of layered width 2 (w.r.t. some layering) with H a subgraph of a planar quasi-4-tree.",
  attack="Disconnected G; BFS layering of G vs of its triangulation.",proof_steps="triangulate OK | apply Thm 3.4 OK (modulo C06/C08 repair) | restrict GAP if 'BFS-layering of G' is meant",
  hypothesis_ledger="No hypotheses beyond planarity.",cross_statement="Uses Theorem 3.4 (C12), itself subject to the repairable orientation defect."),
 alternate_readings=["Literal: layered width w.r.t. a BFS-layering of G (l. 121): not established by the proof, and impossible for disconnected G.","Standard: w.r.t. a layering of G (BFS layering of a triangulated supergraph): established."],
 prover_hint="unclear",prover_note="Formalise with a general layering (edges within or between consecutive layers), not G's own BFS distances.",new_claim_suggested=None))
out=r'C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0022-From_Tripods_to_Bipods_Reducing_the_Queue_Number_of_Planar_Graphs_Costs_Just_One_Leg\math-audit-v5-bal\audit\adversary_B.json'
json.dump({"reviews":R},open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
d=json.load(open(out,encoding='utf-8'))
for r in d['reviews']:
    assert r['exact_quote'] is None or r['exact_quote'] in paper
print("written",len(d['reviews']))
