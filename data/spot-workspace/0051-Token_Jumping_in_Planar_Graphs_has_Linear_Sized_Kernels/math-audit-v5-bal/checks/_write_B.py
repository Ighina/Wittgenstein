import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q14 = r"since each \( z \in C_Y \) has edges only to (possibly) its predecessor and/or successor in the linear order"
Q12 = "Further, since |f_0| ≥ 3 and y'y'' ∉ E(H_Y), in fact f_0 contains exactly two vertices in C_Y"


def R(cid, outcome, err, conf, prover, note, ev, passes, sev=None, cat=None, loc=None, quote=None,
      mh=None, se=None, cex=None, checks=None, alt=None, new=None):
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev,
                category=cat, defect_location=loc, exact_quote=quote, evidence=ev,
                missing_hypothesis=mh, stated_elsewhere=se, counterexample=cex,
                checks=checks or [], passes=passes, alternate_readings=alt or [],
                prover_hint=prover, prover_note=note, new_claim_suggested=new)


reviews = [
R("C11", "NO_DEFECT_FOUND", False, 0.72, "prove",
  "Under C_Y ⊆ V(G)\\X: the X-pair graph is a minor of G (contract each chosen v_Y onto y'), simple planar on X, so |P| ≤ max(1, 3|X|-6) ≤ 3|X|.",
  "Under the reading the paper actually uses (l. 72 writes $|V(G)| = |X| + |C_1| + |C_2| + |C_3|$ as an equality, so the classes $C_Y$ exclude $X$), each X-pair $Y$ has a witness $v_Y\\notin X$ with $N(v_Y)\\cap X=Y$; the edges $v_Yy',v_Yy''$ form a subdivision of the X-pair graph, which is therefore simple planar: $|\\mathcal P|\\le 3|X|-6$ (or $\\le1$ if $|X|=2$).\n\n"
  "**Literal reading fails.** The definition $C_Y=\\{v\\in V(G): N(v)\\cap X=Y\\}$ (l. 11) does not exclude $X$; a vertex of $I_s\\setminus I_t$ may have exactly two neighbours in $I_t$. `checks/C11_pairs.py`: X = 8-cycle $a_0b_0\\dots a_3b_3$ (a's in $I_s$, b's in $I_t$) plus two hubs in $I_s\\cap I_t$, plus a subdivision vertex for every edge of the bipyramid triangulation on X; k=6:\n"
  "```\nplanar: True  |X|= 10  k= 6\nliteral |P| = 32  3|X| = 30  violates: True\nC_Y within V minus X: |P| = 24  3|X|-6 = 24\n|C1| literal = 2  4k = 24\n```\n"
  "So under the literal definition $|\\mathcal P|\\le 3|X|$ is false (only $\\le 4|X|$ follows), and the equality at l. 72 also fails. I take the reading $C_Y\\subseteq V(G)\\setminus X$ as intended (l. 72; Claim 1's use of $I_m$), so this is not a finding. The formaliser MUST define $C_Y$ over $V\\setminus X$.",
  {"restate": "P = {Y ⊆ X : |Y|=2, C_Y ≠ ∅}; claim |P| ≤ 3|X| for planar G.",
   "attack": "Literal C_Y including X vertices: verified planar counterexample |P|=32>30. Intended reading: tight at 3|X|-6, no counterexample.",
   "proof_steps": "subdivision argument OK under the intended reading; parenthetical 'edge of a plane graph with vertex set X' is a GAP under the literal reading (path through an X-vertex)",
   "hypothesis_ledger": "planarity used (Euler); |X|≥3 for 3|X|-6, trivial otherwise; needs C_Y ⊆ V\\X",
   "cross_statement": "the l. 72 equality |V|=|X|+|C_1|+|C_2|+|C_3| is consistent only with C_Y ⊆ V\\X."},
  checks=["checks/C11_pairs.py"],
  alt=["Literal: C_Y over all of V(G) -> claim false (counterexample in checks/C11_pairs.py).",
       "Intended: C_Y over V(G)\\X -> claim true."]),
R("C12", "MISSING_HYPOTHESIS", True, 0.6, "prove",
  "Add |C_Y| ≥ 2; then H_Y ⊇ K_{2,|C_Y|} is 2-connected, the outer face is a cycle avoiding edge y'y'', so it has ≥2 C_Y vertices; K_{3,3} gives ≤2.",
  "For an X-pair with $|C_Y|=1$, $H_Y$ is the path $y'zy''$, and the outer face contains exactly **one** vertex of $C_Y$, not two. The stated justification gives only a lower bound of one: $|f_0|\\ge3$ and $Y$ has only two vertices, so $f_0$ has $\\ge1$ vertex of $C_Y$; the absence of $y'y''$ does not by itself give a second one. With $|C_Y|\\ge2$ the conclusion is true ($H_Y\\supseteq K_{2,m}$ is 2-connected, so the outer boundary is a cycle; a cycle through $\\le1$ vertex of $C_Y$ would need the edge $y'y''$). The paper later allows $z^\\ell=z^r$ (Claim 3 proof: 'Since $N^{Int}(Y_i)\\neq\\emptyset$, the leftmost and rightmost vertex ... are distinct'), so the degenerate case is handled implicitly downstream ($N^{Int}=\\emptyset$). Minor, local repair: assume $|C_Y|\\ge2$, or set $z^\\ell=z^r$ when $|C_Y|=1$. The K_{3,3} 'at most two' argument and the recursive peeling are OK.",
  {"restate": "For X-pair Y and H_Y = G[Y ∪ C_Y] - y'y'', the outer face has exactly two C_Y vertices; peeling gives a linear order of C_Y.",
   "attack": "|C_Y|=1: H_Y = path, outer face has one C_Y vertex.",
   "proof_steps": "≤2 via K_{3,3}: OK; 'exactly two' from |f_0|≥3: WRONG as justified (gives ≥1), true for |C_Y|≥2; recursion OK (z^r stays on outer face).",
   "hypothesis_ledger": "needs |C_Y| ≥ 2, never stated at l. 35",
   "cross_statement": "Claim 3 proof (l. 51) treats z^ℓ = z^r as possible, so the gap is benign."},
  sev="minor", cat="Missing hypothesis", loc="l. 35, construction of z^ℓ, z^r", quote=Q12,
  mh="|C_Y| ≥ 2 (else z^ℓ = z^r and N^Int(Y) = ∅)",
  cex="G = path y' z y'' (k=2, I_s=I_t={y',y''}): C_Y={z}, outer face of H_Y has one C_Y vertex."),
R("C13", "NO_DEFECT_FOUND", False, 0.75, "unclear",
  "Jordan-curve argument on 4-cycles y'z^ℓy''z^r; not formalisable in Mathlib (no plane embeddings).",
  "Audit of l. 51. (i) $N^{Int}(Y_i)$ lies strictly in the bounded side $R_i$ of $C_i=y_i'z_i^\\ell y_i''z_i^r$: if some $z\\in C_{Y_i}$ were outside, the theta graph $\\{y'z^\\ell y'',y'z^ry'',y'zy''\\}$ would have its outer face bounded by $y'zy''$ and one of the other two paths, so $z^\\ell$ or $z^r$ would not be on the outer face of $H_Y$, a contradiction. The paper does not say this, but it is a standard filler (GAP). (ii) $C_1,C_2$ share at most one vertex (the $z$'s lie in disjoint classes; $|Y_1\\cap Y_2|\\le1$), so the bounded regions are disjoint or nested. (iii) Nested case $R_1\\subset R_2$: the paper asserts '$z_2$ lies outside' $C_1$ without argument. It holds because one of $y_2',y_2''$ lies on $C_2$ off $C_1$, hence outside $\\overline{R_1}$, and is adjacent to $z_2$; an edge from $R_1$ to the outside would cross $C_1$ (GAP, fillable). The case $R_2\\subset R_1$ is symmetric. Conclusion holds. Caveat: under the literal reading where $C_Y$ may contain $X$-vertices, $z_1^\\ell$ could equal $y_2'$ and the 'at most one common vertex' step needs care; under the intended reading $C_Y\\subseteq V\\setminus X$ there is no issue.",
  {"restate": "Y_1 ≠ Y_2 X-pairs, z_i ∈ N^Int(Y_i) ⇒ z_1z_2 ∉ E(G).",
   "attack": "bipyramid-type C_Y, shared y vertex, nested 4-cycles: no counterexample.",
   "proof_steps": "N^Int inside C_i: GAP (fillable); ≤1 common vertex: OK; disjoint-or-nested: OK; z_2 outside C_1 in nested case: GAP (fillable via a y_2 neighbour); conclusion: OK",
   "hypothesis_ledger": "planarity/fixed embedding used; N^Int ≠ ∅ gives z^ℓ ≠ z^r",
   "cross_statement": "relies on C12's outer-face property (two C_Y vertices), true when N^Int ≠ ∅."}),
R("C14", "COUNTEREXAMPLE", True, 0.92, "refute",
  "Witness: bipyramid with non-adjacent apexes y',y'' and cycle z1..zm (m≥3), every z_i adjacent to y',y''; I_s=I_t={y',y''}, k=2; G[C_Y]=C_m is not a linear forest.",
  "Let $G$ be the bipyramid: a cycle $z_1\\dots z_m$ ($m\\ge3$) and two non-adjacent apexes $y',y''$ joined to every $z_i$ ($m=3$ gives $K_5-e$). Take $I_s=I_t=\\{y',y''\\}$, $k=2$, $X=\\{y',y''\\}$. Then $Y=\\{y',y''\\}$ is an X-pair, $C_Y=\\{z_1,\\dots,z_m\\}$ and $G[C_Y]=C_m$ contains a cycle. `checks/C14_bipyramid.py`:\n"
  "```\nm=3 planar=True C_Y=['z1', 'z2', 'z3'] G[C_Y] acyclic=False maxdeg=2 |C1 minus X|=0<4k=8\nm=4 planar=True ... G[C_Y] acyclic=False maxdeg=2\nm=6 planar=True ... G[C_Y] acyclic=False maxdeg=2\n```\n"
  "The stated reason also fails. In the embedding (cycle, $y'$ inside, $y''$ outside) the outer face is $y''z_1z_2$ and the peeling order is $z_1,z_m,z_{m-1},\\dots,z_3,z_2$. So $z^\\ell=z_1$ is adjacent to $z^r=z_2$, the last vertex in the order, and not just to its predecessor or successor. What is true: $\\Delta(G[C_Y])\\le2$ (a vertex with three neighbours in $C_Y$, together with $y',y''$, gives $K_{3,3}$), and a cycle component forces $C_Y$ to be exactly that cycle. Hence $G[N^{Int}(Y)]=G[C_Y]-\\{z^\\ell,z^r\\}$ is a linear forest. Claim 4's step (1) (l. 72) needs only $N^{Int}(Y)$ to be a linear forest, so it survives. **But** l. 78/96 need $G[J_s\\cup J_t\\cup J_m]$ to be a linear forest, and $J_s$ includes all of $C_Y$ for $Y\\in\\mathcal P^1$ (l. 80). When $C_Y$ is a cycle that claim inherits this defect (l. 96: 'Since \\( G[J_s \\cup J_t \\cup J_m] \\) is a linear forest'). Severity is minor for this claim; the downstream impact still needs checking.",
  {"restate": "For every X-pair Y, G[C_Y] is acyclic with max degree ≤ 2.",
   "attack": "Bipyramid: G[C_Y] = C_m, planar, and all standing hypotheses (|C_1|<4k, independence) hold — verified.",
   "proof_steps": "'each z has edges only to predecessor/successor': WRONG (edge z^ℓz^r closes a cycle)",
   "hypothesis_ledger": "planarity gives only Δ≤2, not acyclicity",
   "cross_statement": "Claim 4 uses only N^Int linear forest (OK); l. 78/l. 96 'J_s ∪ J_t ∪ J_m induces a linear forest' with J_s ⊇ C_Y for Y ∈ P^1 inherits the defect."},
  sev="minor", cat="Counterexample", loc="l. 53, remark after Claim 3", quote=Q14,
  cex="Bipyramid on cycle z1..zm (m≥3) with apexes y',y'' (k=2, I_s=I_t={y',y''}); G[C_Y]=C_m.",
  checks=["checks/C14_bipyramid.py"],
  new="l. 96: 'G[J_s ∪ J_t ∪ J_m] is a linear forest' — false when some Y ∈ P^1 has G[C_Y] a cycle (J_s takes all of C_Y, l. 80); this feeds Claim 5."),
R("C15", "NO_DEFECT_FOUND", False, 0.78, "prove",
  "Sum the C17/C16/C18/C19 bounds with C_Y ⊆ V\\X; Claim 3 makes G_{P_Big} the disjoint union of the G[N^Int(Y)].",
  "Chain: $|C_2|=|\\bigcup_{Y\\in\\mathcal P}C_Y|\\le 4|\\mathcal P|+2(k-1)\\le 26k$ (C16, C18), $|C_1|<4k$, $|C_3|\\le 8k$, $|X|\\le 2k$, total $\\le 40k$ (C19). Each ingredient checks under the intended reading $C_Y\\subseteq V\\setminus X$. The C14 defect ($G[C_Y]$ may be a cycle) does not reach here: (1) needs only that $G[N^{Int}(Y)]$ is a linear forest, which holds because $\\Delta(G[C_Y])\\le2$ and removing $z^\\ell$ breaks the only possible cycle. Under the literal reading (X-vertices inside classes) $|\\mathcal P|\\le3|X|$ fails (C11), but $|V|=|C_1|+|C_2|+|C_3|$ then loses the $|X|$ term; the constant 40 is then not verified as stated, but the bound stays $O(k)$. 'so G is a linear kernel' is informal and fine.",
  {"restate": "Given |C_1|<4k and α(G_{P_Big}) ≤ k-1: |V(G)| ≤ 40k.",
   "attack": "bipyramid C_Y, classes with |C_Y|=1, k=1: bound holds.",
   "proof_steps": "(1) OK (see C16); arithmetic OK (C18, C19)",
   "hypothesis_ledger": "|C_1|<4k used; planarity via Claims 2, 3 and C11; k ≥ 1 implicit",
   "cross_statement": "uses N^Int linear forest (true), not G[C_Y] linear forest (C14, false)."}),
R("C16", "NO_DEFECT_FOUND", False, 0.8, "prove",
  "N^Int sets are disjoint across Y; a non-Big N^Int is a clique in a Δ≤2 graph with no triangle component (a triangle forces C_Y = triangle, N^Int of size 1), so ≤2; the Big part is a linear forest with α≤k−1, so ≤2(k−1).",
  "Line 63's '$|\\cup(2+|N^{Int}(Y)|)|$' is a notational slip for $\\sum_Y(2+|N^{Int}(Y)|)$; it bounds $|C_Y|\\le 2+|N^{Int}(Y)|$ (equality for $|C_Y|\\ge2$). The '=' on l. 64 holds because the classes are pairwise disjoint. Non-Big: $N^{Int}(Y)$ has no non-adjacent pair, so it induces a clique. $\\Delta(G[C_Y])\\le2$ ($K_{3,3}$) gives clique size $\\le3$, and a triangle component forces $C_Y$ to be that triangle (otherwise no face of $K_5-e$ contains both apexes), whence $|N^{Int}|=1$; so the bound is $\\le2$. Big: $G_{\\mathcal P_{Big}}$ is the disjoint union of the $G[N^{Int}(Y)]$ (Claim 3), each a linear forest, so $|V|\\le2\\alpha\\le2(k-1)$. The paper's l. 72 justification says $N^{Int}(Y)$ is a linear forest. That is true, although the reason offered at l. 53 (C14) is wrong for $C_Y$.",
  {"restate": "|∪_P C_Y| ≤ 4|P| + 2(k-1) under α(G_{P_Big}) ≤ k−1.",
   "attack": "bipyramid C_Y (N^Int a path), triangle C_Y: holds.",
   "proof_steps": "l.63 notation slip OK; l.64 equality OK (disjoint classes); l.65 GAP (needs clique ≤2, fillable); l.66 OK",
   "hypothesis_ledger": "Claim 3 used for the disjoint union; C17 used",
   "cross_statement": "depends on N^Int being a linear forest, not on the false C14."}),
R("C17", "NO_DEFECT_FOUND", False, 0.96, "prove",
  "Induct on components: the path P_n has the alternate-vertex independent set of size ⌈n/2⌉; α is additive over disjoint unions.",
  "Exhaustive check over all labelled linear forests on 1..6 vertices (`checks/C17_linforest.py`):\n```\nchecked 1736 labelled linear forests n<=6: 2*alpha>=|V| holds\n```\nStandard argument: a linear forest is bipartite, so one colour class has $\\ge|V|/2$ vertices. Additivity $\\alpha(H_1+H_2+\\cdots)=\\sum\\alpha(H_i)$ over disjoint unions is also standard.",
  {"restate": "H finite, acyclic, Δ ≤ 2 ⇒ 2α(H) ≥ |V(H)|.",
   "attack": "exhaustive for n≤6; empty graph trivial",
   "proof_steps": "standard bipartite argument OK",
   "hypothesis_ledger": "acyclicity suffices (forests are bipartite); Δ≤2 not needed",
   "cross_statement": "OK"},
  checks=["checks/C17_linforest.py"]),
R("C18", "NO_DEFECT_FOUND", False, 0.97, "prove",
  "omega/linarith over ℕ (or ℤ for k−1): 4p+2(k−1) ≤ 12x+2k ≤ 26k from p ≤ 3x, x ≤ 2k.",
  "`checks/C18_C19_arith.py`: no violations of $4p+2(k-1)\\le 12x+2k\\le 26k$ for $k<40$, $x\\le2k$, $p\\le3x$ (output: `C18 violations (k<40): []`). Symbolically: $4p\\le12x$, $2(k-1)<2k$, and $12x\\le24k$.",
  {"restate": "p ≤ 3x, x ≤ 2k ⇒ 4p + 2(k−1) ≤ 4(3x) + 2k ≤ 26k.",
   "attack": "boundary k=0, x=0: holds (−2 ≤ 0 ≤ 0 over ℤ)",
   "proof_steps": "all OK",
   "hypothesis_ledger": "p ≤ 3x is C11 (true under C_Y ⊆ V\\X); x ≤ 2k",
   "cross_statement": "inherits C11's dependence on the reading"},
  checks=["checks/C18_C19_arith.py"]),
R("C19", "NO_DEFECT_FOUND", False, 0.85, "prove",
  "Arithmetic: x ≤ 2k, c1 < 4k, c2 ≤ 26k, c3 ≤ 8k ⇒ x+c1+c2+c3 ≤ 40k (omega).",
  "$2+4+26+8=40$ (`checks/C18_C19_arith.py`). The equality $|V(G)|=|X|+|C_1|+|C_2|+|C_3|$ holds only if the classes $C_Y$ exclude $X$. Literally (l. 11), every vertex, including those of $X$, lies in exactly one class, so $V(G)=C_1\\sqcup C_2\\sqcup C_3$ and adding $|X|$ overcounts (it should read $\\le$). This is harmless for the bound. 'Claims 1 and 2 give' is accurate: $|C_1|<4k$ by the standing assumption after Claim 1, $|C_3|\\le8k$ by Claim 2, and $|C_2|\\le26k$ from the display.",
  {"restate": "|V(G)| ≤ |X|+|C_1|+|C_2|+|C_3| ≤ 2k+4k+26k+8k = 40k.",
   "attack": "literal reading of C_Y: '=' becomes '≤', bound unaffected",
   "proof_steps": "partition OK; arithmetic OK",
   "hypothesis_ledger": "|X|≤2k, |C_1|<4k (standing), Claim 2, C18",
   "cross_statement": "the equality signals the intended reading C_Y ⊆ V\\X (used in the C11 review)"},
  checks=["checks/C18_C19_arith.py"]),
]

json.dump({"reviews": reviews}, open(os.path.join(D, "audit", "adversary_B.json"), "w", encoding="utf8"),
          ensure_ascii=False, indent=1)
t = open(os.path.join(os.path.dirname(D), "paper.md"), encoding="utf8").read()
for r in reviews:
    if r["exact_quote"]:
        assert r["exact_quote"] in t, r["claim_id"]
print("ok", len(reviews))
