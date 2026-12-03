import json, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def R(cid, outcome, conf, hint, note, evidence, passes, checks=None, alt=None):
    return {"claim_id": cid, "outcome": outcome, "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": evidence, "missing_hypothesis": None, "stated_elsewhere": None,
            "counterexample": None, "checks": checks or [], "passes": passes,
            "alternate_readings": alt or [], "prover_hint": hint, "prover_note": note,
            "new_claim_suggested": None}


LIT = ("Literal reading: $C_Y=\\{v\\in V(G): N(v)\\cap X=Y\\}$ ranges over all of $V(G)$, so vertices of $X$ "
       "themselves lie in some $C_Y$. Charitable reading: $C_Y\\subseteq V(G)\\setminus X$; supported by l. 72 "
       "'$|V(G)| = |X| + |C_1| + |C_2| + |C_3|$' (an equality only if the classes partition $V\\setminus X$) "
       "and by the $v_Y$ construction in Claim 2.")

rev = []
rev.append(R("C01", "NO_DEFECT_FOUND", 0.6, "unclear",
  "Informal only (planarity); soundness rests on Claims 4-7, especially the P^2 induction (C28) and the |V(G')| accounting (C24), reviewed in other batches.",
  "Skeleton is sound: trivial-YES branch (Claim 1, verified here by brute force), $|C_3|\\le 8k$ (Claim 2, conclusion verified under both readings of $C_Y$), $|C_1|<4k$, pruning $C_2$ to $J_s\\cup J_t\\cup J_m$ plus endpoints. "
  "Leads for the other batches (not reported here since the steps are their own claims): "
  "(i) **C28**, l. 114, 'For the base case, we move the token on $y_1''$ to $z_1'$': $Y_1\\in\\mathcal P^2$ means $y_1',y_1''\\in I_s$ both carry tokens and $z_1'\\in C_{Y_1}$ is adjacent to $y_1'$, so this jump does not produce an independent set unless $y_1'$ was vacated first, which the text does not do (it only says $\\sigma$ moves a token off $y_1'$ 'at some (earlier) point'); the induction step has the same shape ($z_{i-1}''$ is adjacent to $y_{i-1}',y_{i-1}''$; the token jumps from $y_i'$). "
  "(ii) **C24**, l. 92: $|V(G')|\\le |X|+|C_1|+|J_s\\cup J_t\\cup J_m|+|C_3|$ omits $C_2$ vertices kept in $G'$ but not in $J_s\\cup J_t\\cup J_m$ (all $C_Y$ with $Y\\notin\\mathcal P_{Big}$, endpoints when $J_s$ stopped early); these number $\\le 4|\\mathcal P|\\le 24k$, so $O(k)$ survives but 67k need not. "
  "(iii) l. 96 and l. 116 cite 'Claim 4' for linear-forest reconfiguration, which is Claim 5 (citation slip). Claim 5 itself agrees with the known fact that TJ reconfiguration is always possible in even-hole-free graphs (forests included).",
  {"restate": "For planar G and independent I_s, I_t with |I_s|=|I_t|=k, either the instance is YES or one computes in poly time an equivalent instance on a subgraph G' with |V(G')| = O(k).",
   "attack": "k=0 and I_s=I_t trivial; kernel planar since G' is a subgraph; consistent with FPT result [4].",
   "proof_steps": "Claim1 OK (verified); Claim2 OK; Claim4 OK modulo C13/C14; Claim6 accounting GAP (C24); Claim7 P^2 base case GAP/WRONG as written (C28); Claim4->Claim5 citation slip.",
   "hypothesis_ledger": "planarity used via 4CT, K33-freeness, Euler, Jordan curve; |I_s|=|I_t|=k throughout; embedding computable in linear time [3,5].",
   "cross_statement": "C_Y definition literal vs intended (see C08); 'Claim 4' cited where Claim 5 is meant."},
  alt=[LIT]))
rev.append(R("C02", "NO_DEFECT_FOUND", 0.99, "prove", "Finset.card_union_le, then |I_s|+|I_t| = 2k.",
  "$|I_s\\cup I_t|\\le |I_s|+|I_t|=2k$. Exhaustive check over subsets of a 7-set, k<=3: `C02 ok: True`.",
  {"restate": "|I_s ∪ I_t| ≤ 2k when |I_s|=|I_t|=k.", "attack": "equality iff disjoint; I_s=I_t gives k.",
   "proof_steps": "OK", "hypothesis_ledger": "cardinalities used", "cross_statement": "consistent with C10, C18, C19, C23"},
  checks=["checks/C05_C10_arith.py"]))
rev.append(R("C03", "NO_DEFECT_FOUND", 0.93, "prove",
  "Formalise with 4CT replaced by a hypothesis that G[C_1] is properly 4-colourable; then C05 + C06 (both directions) + reversibility of token jumps.",
  "Audit: 4CT gives a proper 4-colouring of $G[C_1]$; a colour class of size $\\ge\\lceil|C_1|/4\\rceil\\ge k$ is independent in $G$; take $I_m$ of size $k$. Every $w\\in I_m$ has $\\le1$ neighbour in $X\\supseteq I_s$, so distinct $v\\in I_s$ never target the same $w$; $w_v\\notin I_s$ (else adjacent to $v$ inside independent $I_s$); after $v\\to w_v$ the only $X$-neighbour of $w_v$ was $v$ and $I_m$ is independent, so each intermediate set is independent of size $k$. Remaining tokens sit on $I_s$-vertices with no neighbour in $I_m$, so greedy filling is valid and counts match. Works even if $I_m$ meets $X$ (literal reading). Same for $I_t$; TJ is reversible. Computation with literal $C_Y$ (exhaustive k=1 planar graphs n=4..7, n=7 subsampled; 4000 random planar graphs n=8..13, k=2,3): see C03_claim1.py output (no counterexample).",
  {"restate": "G planar, I_s, I_t independent of size k, |C_1| ≥ 4k (C_1 = vertices with ≤1 neighbour in X) ⇒ I_t reachable from I_s.",
   "attack": "k=0 trivial; I_m ∩ X ≠ ∅ handled; same-target conflict impossible; brute force no counterexample.",
   "proof_steps": "4CT OK; pigeonhole OK; first-round jumps OK; greedy fill OK; symmetry (reversibility) OK.",
   "hypothesis_ledger": "planarity → 4-colourability only; |C_1| ≥ 4k → |I_m| = k; C_1 property → no conflicts.",
   "cross_statement": "C05, C06 consistent."},
  checks=["checks/C03_claim1.py", "checks/C06_token_move.py", "checks/tj_common.py"], alt=[LIT + " Claim survives under both."]))
rev.append(R("C04", "NO_DEFECT_FOUND", 0.95, "prove", "Contrapositive of Claim 1 (C03).",
  "Direct consequence of Claim 1; assuming $|C_1|<4k$ afterwards (l. 25) is legitimate since otherwise the kernel outputs a trivial YES instance.",
  {"restate": "|C_1| < 4k or ISR-TJ(G,I_s,I_t) is YES.", "attack": "reduces to C03", "proof_steps": "OK (by C03)",
   "hypothesis_ledger": "planarity via C03", "cross_statement": "used in C19 as |C_1| ≤ 4k: consistent"}))
rev.append(R("C05", "NO_DEFECT_FOUND", 0.98, "prove", "Pigeonhole over a 4-class partition (e.g. Finset.exists_le_card_fiber_of_mul_le_card).",
  "If $|S|\\ge 4k$ is split into 4 classes, some class has $\\ge k$ elements; '4k/4 = k' is exactly the bound needed, no rounding issue. Exhaustive check k<=5: `C05 pigeonhole ok: True`.",
  {"restate": "Proper 4-colouring of G[C_1], |C_1| ≥ 4k ⇒ independent I_m ⊆ C_1 with |I_m| = k.", "attack": "|S| = 4k with sizes (k,k,k,k) still fine; k = 0.",
   "proof_steps": "OK", "hypothesis_ledger": "properness → independence", "cross_statement": "OK"},
  checks=["checks/C05_C10_arith.py"]))
rev.append(R("C06", "NO_DEFECT_FOUND", 0.95, "prove",
  "Induct on #tokens off I_m: if some token v has a neighbour w in I_m jump v→w (w's unique I_s-neighbour), else jump any token off I_m onto a free I_m vertex.",
  "Restated generalisation (I_s, I_m independent of size k, each vertex of I_m has ≤1 neighbour in I_s ⇒ I_m reachable from I_s) checked exhaustively over all graphs on n ≤ 6 vertices, k ≤ 3: `instances 3198215 failures 0`. Hint 'I_m ∩ I_s nonempty' is harmless (those tokens are in place and have no neighbour in I_m); 'two tokens targeting the same w' is excluded by the ≤1-neighbour property.",
  {"restate": "see claims.json restatement", "attack": "exhaustive n ≤ 6, k ≤ 3", "proof_steps": "first round OK; greedy round OK",
   "hypothesis_ledger": "≤1 neighbour in I_s gives distinct targets and independence after each jump",
   "cross_statement": "C27 reuses this argument under a different hypothesis (reviewed elsewhere)"},
  checks=["checks/C06_token_move.py", "checks/tj_common.py"]))
rev.append(R("C07", "NO_DEFECT_FOUND", 0.85, "prove",
  "Robust route: bipartite planar subgraph X vs C_3\\X gives 3r ≤ e ≤ 2(|X|+r)−4, so |C_3\\X| ≤ 2|X|−4; plus |C_3 ∩ X| ≤ |X|; total ≤ 3|X| ≤ 6k ≤ 8k.",
  "Conclusion $|C_3|\\le 8k$ holds under both readings of $C_Y$. Charitable reading ($C_Y\\subseteq V\\setminus X$): paper's route ($\\le 2|X|-4$ nonempty classes, each of size $\\le2$) is correct. Literal reading: the intermediate class count fails (C08, cube witness: 20 classes vs $2|X|=16$) but there $|C_3|=20\\le 32=8k$, and in general $|C_3|\\le(2|X|-4)+|X|\\le 6k$. So the claim survives; only the C08 step is reading-dependent.",
  {"restate": "G planar ⇒ |C_3| ≤ 8k, C_3 = vertices with ≥3 neighbours in X.",
   "attack": "cube + face vertices (literal reading): |C_3| = 20 ≤ 32; |X| < 3 ⇒ C_3 = ∅.",
   "proof_steps": "class count OK under charitable reading (GAP: 'if not already present' edge subtlety, filled by bipartite Euler); |C_Y| ≤ 2 OK; arithmetic OK.",
   "hypothesis_ledger": "planarity: Euler + K33-freeness; |X| ≤ 2k", "cross_statement": "C_Y definition (l. 11) vs accounting (l. 72), see C08."},
  checks=["checks/C08_facecount.py"], alt=[LIT + " Claim true under both."]))
rev.append(R("C08", "NO_DEFECT_FOUND", 0.7, "unclear",
  "True if C_Y ranges over V(G)\\X (bipartite Euler gives ≤ 2|X|−4); FALSE under the literal definition over all V(G) — refute with the cube witness if formalised literally (notation.md's Finset.univ.filter is literal).",
  "**Reading-dependent.** Under the literal definition (l. 11, $v\\in V(G)$) the statement is false: $G$ = cube $Q_3$ with $I_s,I_t$ its two colour classes ($k=4$, $|X|=8$) plus, in each of its 6 square faces $abcd$, two new vertices adjacent to $\\{a,b,c\\}$ and $\\{a,c,d\\}$. Output: `planar: True`; `|X| = 8  #Y(|Y|>=3, C_Y nonempty) = 20  2|X| = 16`; `#Y realised only by X-vertices: 8` (the sets $N(v)\\cap X$, $v\\in X$). Under the charitable reading ($C_Y\\subseteq V\\setminus X$, presupposed by the $v_Y$ construction and by the l. 72 equality) the count is 12 $\\le 2|X|-4$ and the claim holds (planar bipartite graph between $X$ and outside vertices of $X$-degree $\\ge3$: $3r\\le e\\le 2(|X|+r)-4$). Per the alternate-readings rule this is not reported as a defect; the downstream bound C07 survives either way. Recommend the formaliser define $C_Y$ over $V\\setminus X$. Minor sketch gap: when edge $y_iy_j$ is 'already present' the face assignment is not argued, but the bipartite Euler bound fills it.",
  {"restate": "#{Y ⊆ X : |Y| ≥ 3, C_Y ≠ ∅} < 2|X| (indeed ≤ 2|X|−4 for |X| ≥ 3).",
   "attack": "cube witness breaks the literal reading; |X| = 0 makes '0 < 0' false but is vacuous for C_3.",
   "proof_steps": "auxiliary plane graph: GAP (fillable); Euler: OK",
   "hypothesis_ledger": "planarity; implicit |X| ≥ 1",
   "cross_statement": "definition l. 11 vs l. 72 accounting disagree on whether X ⊆ ∪ C_Y"},
  checks=["checks/C08_facecount.py"], alt=[LIT + " Fails literally (cube witness), holds charitably."]))
rev.append(R("C09", "NO_DEFECT_FOUND", 0.95, "prove",
  "Three vertices of C_Y and three of Y span a K_{3,3} subgraph (C_Y ∩ Y = ∅ since v ∉ N(v)), contradicting K33-freeness.",
  "Holds under both readings: $v\\in C_Y\\Rightarrow v\\notin Y$ (no loops), so three vertices of $C_Y$ and three of $Y$ span a (not necessarily induced) $K_{3,3}$, impossible in a planar graph. In the cube witness max $|C_Y|=1$.",
  {"restate": "G has no K33 subgraph, Y ⊆ X, |Y| ≥ 3 ⇒ |C_Y| ≤ 2.", "attack": "C_Y meeting X: still disjoint from Y.",
   "proof_steps": "OK", "hypothesis_ledger": "planar ⇒ no K33 subgraph", "cross_statement": "OK"},
  checks=["checks/C08_facecount.py"]))
rev.append(R("C10", "NO_DEFECT_FOUND", 0.99, "prove", "omega from |X| ≤ 2k.",
  "$2(2|X|)=4|X|\\le 8k=4(2k)$. `C10 ok: True`.",
  {"restate": "x ≤ 2k ⇒ 2(2x) ≤ 4(2k).", "attack": "x = 2k equality", "proof_steps": "OK",
   "hypothesis_ledger": "|X| ≤ 2k", "cross_statement": "OK"},
  checks=["checks/C05_C10_arith.py"]))
with open(os.path.join(BASE, "audit", "adversary_A.json"), "w", encoding="utf-8") as f:
    json.dump({"reviews": rev}, f, indent=1, ensure_ascii=False)
print("written", len(rev))
