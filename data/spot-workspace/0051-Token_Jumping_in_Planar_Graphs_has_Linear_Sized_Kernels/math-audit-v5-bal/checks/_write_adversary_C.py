import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(base, '..', 'paper.md'), encoding='utf-8').read()
def q(s):
    assert s in paper, s
    return s
R = []
R.append(dict(claim_id="C20", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.9, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Exhaustive BFS over every linear forest with $n\\le 11$ vertices and every $k$: the token-jumping graph on independent $k$-sets is connected and its diameter never exceeds $k$ (so a fortiori $\\le 2k$). Script output: `violations: [] count 0`; `max diam/k over instances with diam>k: 0`. The sketch (canonicalise each set in $\\le k$ jumps, then concatenate one sequence with the reverse of the other) gives $2k$; the canonical left-filling keeps independence if 'as far left as possible' means the leftmost slot non-adjacent to already-placed tokens.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C20_linear_forest_tj.py"],
 passes=dict(restate="For every finite linear forest H, every k, and independent k-sets I,J of H, there is a TJ sequence I->J through independent k-sets of length <= 2k.",
   attack="Boundary cases k=alpha(H) (maximum sets on odd paths), P2+P2, single path, isolated vertices; exhaustive n<=11: no violation, diameter <= k.",
   proof_steps="order paths, push tokens left: GAP (sketch only) / count <= k per side: OK / concatenation via reversibility: OK",
   hypothesis_ledger="Linear forest used for the canonical left-filling; equal sizes (k) used for reversibility.",
   cross_statement="Used at l. 96 and l. 116 where the paper cites it as 'Claim 4' (numbering slip; Claim 4 is the kernel-size claim). Not a mathematical defect."),
 alternate_readings=[], prover_hint="prove", prover_note="Induct on k: every independent k-set reaches the canonical greedy-leftmost set in <= k jumps; use ReflTransGen symmetry.", new_claim_suggested=None))

R.append(dict(claim_id="C21", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="minor", category="Invalid inference",
 defect_location="proof outline of Theorem 1, l. 96",
 exact_quote=q("Since \\( G[J_s \\cup J_t \\cup J_m] \\) is a linear forest"),
 evidence="$J_s$ contains, for every $Y\\in\\mathcal P^1$, *all* of $C_Y$ including the endpoints $z^\\ell,z^r$, and for $Y\\in\\mathcal P^2$ the endpoints. Claim 3 only rules out edges between *interior* vertices of distinct X-pairs, and the linear-forest remark (l. 53) is per single $C_Y$. Endpoints of distinct X-pairs may be adjacent. Explicit planar instance ($k=3$, $I_s=\\{a,c,e\\}$, $I_t=\\{b,d,f\\}$, $C_{ab}=\\{u_1,u_1'\\}$, $C_{cd}=\\{u_2,u_2'\\}$, $C_{ef}=\\{u_3,u_3'\\}$, triangle $u_1u_2u_3$, and $C_{ac}$ = 7 common neighbours so $\\mathcal P_{Big}\\neq\\emptyset$): the three pairs are in $\\mathcal P^1$ with empty interiors, so the stopping rule never fires and $J_s\\supseteq\\{u_1,u_2,u_3\\}$. Script: `planar: True`, `cycle in G[J_s-part]: [('u2','u1'),('u1','u3'),('u3','u2')]`, `is forest: False`. So the sentence is false. Repair: the tokens actually end on interior vertices only ($J_1\\subseteq\\cup_{\\mathcal P^1}N^{Int}$, or $J_m$), and $G[\\cup_{Y\\in\\mathcal P}N^{Int}(Y)]$ is a linear forest by Claim 3 + l. 53, so Claim 5 applies there. Also 'Claim 4' should read 'Claim 5'.",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="planar G: X={a..f}, u_i,u_i' common nbrs of the i-th pair {a,b},{c,d},{e,f}; u1u2u3 triangle; w0..w6 common nbrs of a,c",
 checks=["checks/C21_endpoint_triangle.py"],
 passes=dict(restate="G[J_s ∪ J_t ∪ J_m] is acyclic with max degree <= 2, hence Claim 5 reconfigures between the J_s∪J_m and J_t∪J_m configurations.",
   attack="Endpoints z^l,z^r of different X-pairs adjacent -> triangle; verified planar instance.",
   proof_steps="linear-forest assertion: WRONG / application of Claim 5 (cited as Claim 4): OK once restricted to interiors",
   hypothesis_ledger="Uses Claim 3 (interiors only) and l. 53 (single C_Y) beyond their scope.",
   cross_statement="Claim 3 hypothesis z_i ∈ N^Int(Y_i) not met by endpoints in J_s; misnumbered citation Claim 4 vs Claim 5."),
 alternate_readings=["If J_s, J_t are read as only their interior parts the sentence is true, but l. 80 explicitly adds C_Y and the leftmost/rightmost vertices."],
 prover_hint="refute", prover_note="Witness: three X-pairs with 2-vertex classes whose first vertices form a triangle; all lie in J_s.",
 new_claim_suggested="G[∪_{Y∈P} N^Int(Y)] is a linear forest (Claim 3 + l. 53) — the statement the proof actually needs."))

R.append(dict(claim_id="C22", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.72, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Literally the display bounds the whole union $|\\bigcup_{Y\\in\\mathcal P^1}N^{Int}(Y)|$, which is unbounded when the stopping point occurs. The intended (and needed) quantity is $|J_s\\cap\\bigcup_{\\mathcal P^1}N^{Int}(Y)|$: if the stopping point never occurs the union has $\\alpha\\le k-1$, so size $\\le 2(k-1)$; if it occurs, $\\alpha$ of the included interior part is exactly $k$ (adding one vertex raises $\\alpha$ by at most 1), so that part has $\\le 2k$ vertices. Additivity of $\\alpha$ over distinct $Y$ uses Claim 3; $\\alpha\\ge n/2$ for linear forests is C17. Sound under the charitable reading.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="|J_s ∩ ∪_{Y∈P^1} N^Int(Y)| <= 2k.",
   attack="Stopping point occurs early: whole union large but J_s-part bounded; no counterexample to the intended statement.",
   proof_steps="alpha additivity via Claim 3: OK / alpha >= n/2: OK / '<= k by construction': OK for the J_s part (alpha rises by <= 1 per added vertex)",
   hypothesis_ledger="Claim 3, C14 (linear forest), C17 used; all apply to interior vertices.",
   cross_statement="consistent with l. 80 stopping rule"),
 alternate_readings=["Literal: whole union <= 2k — false when stopping occurs, but not what the count needs.", "Charitable: J_s-part <= 2k — true."],
 prover_hint="prove", prover_note="Abstract form: a disjoint union of paths with alpha <= k has <= 2k vertices.", new_claim_suggested=None))

R.append(dict(claim_id="C23", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="minor", category="Sign/Arithmetic error",
 defect_location="proof of Claim 6, display l. 87-89, last line",
 exact_quote=q("< 4|\\mathcal{P}| + 2k < 12|X| + 2k < 24k + 2k = 26k."),
 evidence="Two strict links are false on admissible instances. (i) $12|X|+2k<24k+2k$ fails whenever $|X|=2k$, i.e. $I_s\\cap I_t=\\emptyset$ (e.g. $k=1$, $|X|=2$: $26<26$ false). (ii) $\\sum_{\\mathcal P^1}2+2k+\\sum_{\\mathcal P^2}4<4|\\mathcal P|+2k$ holds with equality when $\\mathcal P^1=\\emptyset$. Script: `('12|X|+2k<24k+2k', 1, 2)` ... and `('2|P1|+4|P2|<4|P|', 0, p2)` for all p2; `k=1,|X|=2: 26 < 26 ? False`. The conclusion $|J_s|\\le 26k$ survives with $\\le$ throughout (strictness is even recoverable from $|\\mathcal P|\\le 3|X|-6$ for $|X|\\ge3$), and only $\\le 26k$ is used at l. 92.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample="x=|X|=2k (k=1, x=2): 12x+2k = 26 = 24k+2k", checks=["checks/C23_strict.py"],
 passes=dict(restate="For naturals x<=2k: 12x+2k < 24k+2k; and 2|P^1|+4|P^2| < 4|P|.",
   attack="Boundary x=2k; P^1 empty.",
   proof_steps="first <: WRONG (equality when P^1=∅) / second <: OK via Euler (|P|<=3|X|-6) but the paper only cites |P|<=3|X| / third <: WRONG at |X|=2k",
   hypothesis_ledger="|X|<=2k (C02) is non-strict; strictness not available.",
   cross_statement="C11 gives |P|<=3|X| non-strict, so the paper's own cited bound does not support '<' either."),
 alternate_readings=[], prover_hint="refute", prover_note="k=1, x=2: ¬(12*2+2*1 < 24*1+2*1).", new_claim_suggested=None))

R.append(dict(claim_id="C24", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="minor", category="Missing case",
 defect_location="proof of Claim 6, l. 92",
 exact_quote=q("Thus, \\( |V(G')| \\leq |X| + |C_1| + |J_s \\cup J_t \\cup J_m| + |C_3| \\leq 2k + 4k + 53k + 8k = 67k. \\)"),
 evidence="$G'$ deletes only $(\\cup_{Y\\in\\mathcal P_{Big}}N^{Int}(Y))\\setminus(J_m\\cup J_s\\cup J_t)$, so it retains the endpoints $z^\\ell,z^r$ of every pair and all of $C_Y$ for every non-Big pair. These are in $J_s\\cup J_t$ only if both constructions reach $Y$; when the stopping point fires (l. 80) they are retained but counted nowhere. Planar instance ($k=2$, $I_s=\\{a,c\\}$, $I_t=\\{b,d\\}$, $C_{ab}$ = 6 common neighbours, $C_{ad},C_{cb},C_{cd}$ = 3 common neighbours each; $\\{a,b\\}\\in\\mathcal P^1$ for both $I_s,I_t$, processed first, stops after $e_1,e_2,e_3$). Script: `|V(G')| = 17  RHS |X|+|C1|+|J|+|C3| = 4 + 4 + 3 + 0 = 11`, `retained C_2 vertices not in J_s∪J_t∪J_m: ['e6','p0',...,'r2']`, `inequality holds: False`. The $O(k)$ (even $67k$) bound survives with a different accounting: retained $C_2$ vertices $\\le 4|\\mathcal P| + k + (2k+2|\\mathcal P^2_s|)+(2k+2|\\mathcal P^2_t|)\\le 8|\\mathcal P|+5k\\le 53k$.",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="k=2, X={a,b,c,d}; C_ab = 6 common nbrs, C_ad,C_cb,C_cd = 3 common nbrs; J_s=J_t={e1,e2,e3}, J_m={e2,e3}: |V(G')|=17 > 11",
 checks=["checks/C24_accounting.py"],
 passes=dict(restate="V(G') ⊆ X ∪ C_1 ∪ (J_s∪J_t∪J_m) ∪ C_3, hence the numeric bound.",
   attack="Stopping rule fires before non-Big pairs / Big endpoints are added: they stay in G' uncounted. Verified instance.",
   proof_steps="containment: WRONG (missing retained C_2 vertices) / arithmetic 2k+4k+53k+8k=67k: OK",
   hypothesis_ledger="Implicitly assumes every retained C_2 vertex lies in J_s ∪ J_t, true only if neither construction stops early.",
   cross_statement="l. 80 stopping rule ('we are done forming J_s') vs l. 92 accounting."),
 alternate_readings=[], prover_hint="refute", prover_note="Witness above: 17 > 11; the 67k total itself is not refuted.", new_claim_suggested=None))

R.append(dict(claim_id="C25", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.97, severity=None, category=None,
 defect_location=None, exact_quote=None, evidence="`arith 53k,67k: 53 67` — 26+26+1=53 and 2+4+53+8=67.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C23_strict.py"],
 passes=dict(restate="26k+26k+k=53k; 2k+4k+53k+8k=67k.", attack="none possible", proof_steps="OK", hypothesis_ledger="none",
   cross_statement="Inputs |J_s|,|J_t|<=26k (C23, with <= not <) and |J_m|=k."),
 alternate_readings=[], prover_hint="prove", prover_note="ring/omega.", new_claim_suggested=None))

R.append(dict(claim_id="C26", outcome="PROOF_DEFECT", error_detected=True, confidence=0.75, severity="minor", category="Domain/Constraint violation",
 defect_location="construction of G' (l. 78) as used in Claim 7 (l. 104-108)",
 exact_quote=q("form \\( G' \\) from \\( G \\) by deleting \\( (\\cup_{Y \\in \\mathcal{P}_{Big}} N^{\\mathrm{Int}}(Y)) \\setminus (J_m \\cup J_s \\cup J_t) \\)"),
 evidence="ISR-TJ$(G',I_s,I_t)$ requires $I_s,I_t\\subseteq V(G')$, but the deleted set can contain a vertex of $X$: $C_Y$ is defined over all of $V(G)$, so $x\\in I_s$ with $N(x)\\cap X=\\{b,d\\}\\subseteq I_t$ lies in $C_{\\{b,d\\}}$, possibly in its interior. Planar instance ($k=2$, $I_s=\\{a,x\\}$, $I_t=\\{b,d\\}$, $C_{bd}=\\{c_1,c_2,x,c_3,c_4\\}$, $C_{ab}=\\{e_1..e_5\\}$; $\\{a,b\\}$ processed first so both $J_s,J_t$ stop at $\\{e_1,e_2,e_3\\}$; $J_m=\\{e_2,e_3\\}$). Script: `deleted: ['e4', 'x']  I_s ⊆ V(G')? False`. So Claim 7 is not well-posed for this $G'$; the proof's first sentence ('Since $G'\\subseteq G$ ...') presupposes it. Repair: never delete vertices of $X$ (costs $\\le 2k$, consistent with the $|X|$ term at l. 92). Independently, the P^2 case of the proof has a failing step (C28), the closing step is misordered (C29), and the combining sentence at l. 96 is false as stated (C21); with those, the proof of Claim 7 as written does not go through, though no counterexample to the (repaired) equivalence was found.",
 missing_hypothesis="X = I_s ∪ I_t must be excluded from the deleted set (or I_s,I_t ⊆ V(G') stated)", stated_elsewhere=None,
 counterexample="k=2, I_s={a,x}, I_t={b,d}, x a common nbr of b,d interior to C_bd; x deleted from G'", checks=["checks/C26_X_deleted.py"],
 passes=dict(restate="For the constructed G' ⊆ G: I_t reachable from I_s in G' iff in G.",
   attack="X vertices inside Big interiors get deleted -> instance ill-defined (verified).",
   proof_steps="NO in G => NO in G': OK (given I_s,I_t ⊆ V(G')) / reduction to (a): OK / P^1 case (C27): OK / P^2 case (C28): WRONG base step / final (C29): misordered / combine via l. 96 linear-forest claim (C21): WRONG as stated",
   hypothesis_ledger="Needs I_s ∪ I_t ⊆ V(G') — never ensured; needs z_i',z_i'' ∈ V(G') — true via J_s, not J_m as stated.",
   cross_statement="l. 114 says the non-adjacent pair of N^Int(Y_i) lies in J_m; J_m is an arbitrary k-set in G_{P_Big} and need not meet N^Int(Y_i); l. 80 puts such a pair in J_s."),
 alternate_readings=["If G' is read as also retaining X (implicit in the |X| term at l. 92), the well-posedness issue disappears; the C28 defect remains."],
 prover_hint="unclear", prover_note="Embedding-dependent; informal only. Repaired statement (keep X) plausible but the P^2 argument needs rework.",
 new_claim_suggested="I_s ∪ I_t ⊆ V(G') (fails for the l. 78 construction)."))

R.append(dict(claim_id="C27", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="$z_s\\notin V(G')$ and $z_s\\in C_Y$, $Y\\in\\mathcal P^1$, force the stopping point (otherwise all of $C_Y$ is in $J_s$), so $J_1$ exists. Each $w\\in J_1\\subseteq N^{Int}(Y)$, $Y\\in\\mathcal P^1$, has $N(w)\\cap I_s\\subseteq Y\\cap I_s$ of size $\\le1$, so moving the unique $I_s$-neighbour's token onto $w$ is legal; tokens already on $J_1$ are pairwise non-adjacent; then every unoccupied $w\\in J_1$ has no token neighbour and the greedy fill works since $|J_1|=k$. A token of $I_s$ may itself lie in $J_1$ (an $I_s$-vertex can belong to $C_Y$ with $Y\\subseteq I_t$); harmless. Same mechanism as C06. Only caveat: $I_s\\subseteq V(G')$ is needed (see C26).",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="If J_1 ⊆ J_s ∩ ∪_{P^1} N^Int is independent of size k, I_s reaches J_1 by TJ in G'.",
   attack="w adjacent to two I_s tokens? impossible (Y∈P^1). I_s vertex inside J_1? harmless.",
   proof_steps="existence of J_1: OK / v->w moves: OK (<=1 I_s neighbour) / greedy: OK",
   hypothesis_ledger="P^1 (<=1 vertex of Y in I_s) used for each move; independence of J_1 used.",
   cross_statement="consistent with C06 and l. 80."),
 alternate_readings=[], prover_hint="prove", prover_note="Abstract C06: a target independent set whose vertices have <=1 neighbour in the source is TJ-reachable.", new_claim_suggested=None))

R.append(dict(claim_id="C28", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="critical", category="Invalid inference",
 defect_location="proof of Claim 7, P^2 case, base case of the induction (l. 114)",
 exact_quote=q("For the base case, we move the token on \\( y_1'' \\) to \\( z_1' \\)."),
 evidence="$Y_1\\in\\mathcal P^2$, so both $y_1',y_1''\\in I_s$ carry tokens, and $z_1'\\in N^{Int}(Y_1)\\subseteq C_{Y_1}$ is by definition adjacent to **both** $y_1'$ and $y_1''$. Read literally (tokens on $I_s$), jumping $y_1''\\to z_1'$ produces a set containing the edge $y_1'z_1'$: illegal. The induction step then moves $y_2'\\to z_1''$, also adjacent to $y_1'$, and the token on $y_1'$ is never moved by the construction. The only way out is to first replay $\\sigma$ until it moves the token off $y_1'$ (suggested by 'By symmetry, assume $\\sigma$ first moves a token off of $y_1'$'), but the proof never says so, and then the configuration is whatever $\\sigma$ produced: tokens may sit on non-$X$ neighbours of $z_1'$ (e.g. a vertex $u\\in C_1$ with $N(u)\\cap X=\\{y_1'\\}$ adjacent to $z_1'$, which is exactly where $\\sigma$ may have jumped the $y_1'$ token), so the base move is again blocked, and the induction hypothesis 'no token appears on the closed neighborhood of $z_{i-1}''$' is asserted, not established. Further, l. 114 says $z_i',z_i''$ 'lie in $J_m$', but $J_m$ is an arbitrary independent $k$-set of $G_{\\mathcal P_{Big}}$ (l. 78) and need not meet $N^{Int}(Y_i)$ at all (e.g. when $a>k/2$); the pair is in $J_s$ by l. 80. The P^2 case is the main case of Claim 7, so the equivalence proof is incomplete as written.",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="Literal reading: the configuration after the base move contains y_1' and z_1' with y_1'z_1' ∈ E(G) (z_1' ∈ C_{Y_1} ⇒ N(z_1')∩X = Y_1 ∋ y_1').", checks=[],
 passes=dict(restate="From I_s (or the σ-prefix configuration) the tokens on ∪Y_i can be moved to z_1',z_1'',...,z_a' one at a time.",
   attack="Base move onto z_1' while y_1' occupied; σ-prefix tokens adjacent to z_1'; z's not in J_m.",
   proof_steps="σ first leaves some Y_i: OK / base y_1''->z_1': WRONG (y_1' occupied, or unjustified after σ-prefix) / IH 'closed nbhd of z_{i-1}'' token-free': GAP / step moves: OK given IH (z_{i-1}'' has X-nbrs Y_{i-1}, both vacated; Claim 3 for other interiors) / 'z_i',z_i'' in J_m': WRONG (they are in J_s)",
   hypothesis_ledger="Uses that y_1' is vacated, never arranged; uses z's ∈ V(G'), true via J_s not J_m.",
   cross_statement="l. 78 J_m arbitrary vs l. 114 'lie in J_m'; l. 80 is the source of the pair."),
 alternate_readings=["Literal (start from I_s): base move illegal.", "σ-prefix replay: base move unjustified; tokens may block z_1'."],
 prover_hint="unclear", prover_note="Informal only; a repair would replay σ to its first move off ∪Y_i and argue the destination can be redirected.", new_claim_suggested=None))

R.append(dict(claim_id="C29", outcome="PROOF_DEFECT", error_detected=True, confidence=0.7, severity="minor", category="Misapplied result",
 defect_location="proof of Claim 7, final paragraph (l. 116)",
 exact_quote=q("by Claim 4 we move all tokens on \\( \\cup_{i=1}^a \\{z_i', z_i''\\} \\) to \\( J_m \\). Finally, we greedily move all remaining tokens to \\( J_m \\)."),
 evidence="Claim 5 (cited as 'Claim 4', which is the kernel-size claim) reconfigures within a linear forest $H$ only when nothing outside $H$ interferes. Here $H=G[\\{z_i',z_i''\\}\\cup J_m]$ is a linear forest (interiors; Claim 3), but tokens remain outside $H$ on $I_s\\setminus\\cup Y_i$, and a vertex $w\\in J_m\\cap N^{Int}(Y)$ with $Y\\in\\mathcal P^1$ is adjacent to the $I_s$-vertex of $Y$. Concrete: $k=3$, $I_s=\\{y',y'',v\\}$, $Y_1=\\{y',y''\\}\\in\\mathcal P^2\\cap\\mathcal P_{Big}$, $\\{v,t\\}$ ($t\\in I_t$) a Big pair with $\\ge3$ independent interior vertices, $J_m\\subseteq N^{Int}(\\{v,t\\})$: every $J_m$ vertex is adjacent to $v$, which still holds a token, so the prescribed first step (z-tokens into $J_m$) cannot make a single legal jump. The order must be reversed (Claim-1-style moves of the remaining $I_s$ tokens onto their $J_m$-neighbours first, then Claim 5), which is a local repair.",
 missing_hypothesis=None, stated_elsewhere=None,
 counterexample="k=3, I_s={y',y'',v}, J_m ⊆ N^Int({v,t}): after the induction the z-token cannot jump into J_m while v is occupied", checks=[],
 passes=dict(restate="Tokens on the z's reach J_m via Claim 5; then remaining tokens reach J_m greedily.",
   attack="Outside tokens adjacent to J_m block Claim 5's moves.",
   proof_steps="Claim 5 in H: WRONG as ordered (outside interference) / greedy fill: GAP (needs the Claim 1 neighbour-first trick) / citation Claim 4: typo",
   hypothesis_ledger="Claim 5 requires reconfiguration inside H alone; outside tokens not accounted for.",
   cross_statement="Claim 4 vs Claim 5 numbering; z's in J_s not J_m (C28)."),
 alternate_readings=["If 'greedily' is read as including Claim-1 neighbour-first moves performed before the Claim 5 step, the conclusion holds."],
 prover_hint="unclear", prover_note="Informal; repair by reordering.", new_claim_suggested=None))

out = {"reviews": R}
with open(os.path.join(base, 'audit', 'adversary_C.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("written", len(R))
