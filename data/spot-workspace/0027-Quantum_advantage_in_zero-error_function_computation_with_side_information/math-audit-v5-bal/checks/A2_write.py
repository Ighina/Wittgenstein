import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
P = open(os.path.join(AUD, '..', 'paper.md'), encoding='utf-8').read()
Q12 = r"\(\Leftarrow\): By Proposition 5 and the fact \( V(G^{\vee m}) = V(G^{\boxtimes m}) \), it suffices to show \( E(G^{(m)}) \subseteq E(G^{\vee m}) \)."
Q15 = r"Choose any distribution \( p_{XY} \) s.t. \( p_{XY}(x, y) > 0 \) if and only if vertex \( x \) is incident with edge \( y \)."
for q in (Q12, Q15):
    assert q in P, q


def nd():
    return dict(severity=None, category=None, defect_location=None, exact_quote=None,
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None,
                alternate_readings=[], new_claim_suggested=None)


R = []
r = nd(); r.update(
    claim_id="C08", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.93,
    evidence=("Statement true under the standing Assumption 1 (l.102-104). Proof (App. B-A) is not in this copy. "
              "Direct argument: distinct $\\mathbf x,\\mathbf x'$ adjacent in $G^{\\boxtimes m}$ have every coordinate equal or adjacent "
              "and at least one adjacent coordinate $j$; take $y_j$ witnessing the edge, $y_i$ with $p(x_i,y_i)>0$ (Assumption 1) when "
              "$x_i=x'_i$, edge witnesses elsewhere; the product is $>0$ and $f$ differs at $j$. Random test (`checks/C08_C12_random.py`, "
              "400 instances, m=2,3): `failures 0`. Without Assumption 1 it fails (C15 script: isolated vertex 2 gives $(2,0)\\sim(2,1)$ "
              "in $G^{\\boxtimes2}$ but not in $G^{(2)}$), but Assumption 1 is stated for the rest of the paper."),
    stated_elsewhere="Assumption 1, l.102-104 (standing)",
    checks=["checks/C08_C12_random.py", "checks/C15_isolated_vertex.py"],
    passes=dict(restate="Under Assumption 1, for all m>=1: E(G^{⊠m}) ⊆ E(G^{(m)}) on X^m.",
                attack="random small instances m=2,3; Assumption-1-violating instance fails (excluded by standing assumption)",
                proof_steps="proof absent in copy; coordinatewise witness construction OK",
                hypothesis_ledger="Assumption 1 used for coordinates x_i=x'_i; distinctness gives an adjacent coordinate",
                cross_statement="consistent with Thm 1 proof l.416, which uses the same Assumption-1 step"),
    prover_hint="prove",
    prover_note="choose y coordinatewise: edge witness on adjacent coords, Assumption-1 witness on equal coords; product of positives is positive.")
R.append(r)

r = nd(); r.update(
    claim_id="C09", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.95,
    evidence=("If $\\mathbf x\\sim\\mathbf x'$ in $G^{(m)}$ via $\\mathbf y$ with $\\prod_i p(x_i,y_i)p(x'_i,y_i)>0$ and "
              "$f(x_j,y_j)\\ne f(x'_j,y_j)$, then $x_j\\ne x'_j$ and $y_j$ witnesses $(x_j,x'_j)\\in E(G)$, so $\\mathbf x\\sim\\mathbf x'$ "
              "in $G^{\\vee m}$. No Assumption 1 needed. Random test: `failures 0`."),
    checks=["checks/C08_C12_random.py"],
    passes=dict(restate="For all m>=1, E(G^{(m)}) ⊆ E(G^{∨m}) (OR product: some coordinate adjacent).",
                attack="random instances, m=2,3",
                proof_steps="single step OK",
                hypothesis_ledger="no hypothesis needed beyond definitions",
                cross_statement="OR-product Def. 3 (l.78-84) case split equals 'some coordinate adjacent' since adjacency implies distinctness"),
    prover_hint="prove",
    prover_note="the coordinate j where f differs is an edge of G witnessed by y_j (positive product gives positive factors).")
R.append(r)

r = nd(); r.update(
    claim_id="C11", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85,
    evidence=("Statement true. (⇐) all non-edges C1: any $G^{(m)}$-edge has each coordinate equal or sharing a positive $y_i$, hence "
              "(not C1) adjacent, so $G^{(m)}\\subseteq G^{\\boxtimes m}$; with Prop. 5 equality. (⇒) if some non-edge $(x_2,x'_2)$ is C2 "
              "and $(x_1,x'_1)\\in E(G)$ (nontrivial), then $[x_1,x_2]\\sim[x'_1,x'_2]$ in $G^{(2)}$ but not in $G^{\\boxtimes2}$. Random "
              "check over 298 nontrivial instances: `failures 0`. Nontriviality is needed (edgeless $G$ with a C2 non-edge makes RHS false "
              "while LHS holds) and is stated (l.121). Proof caveat: App. B-B in this copy (l.400-424) contains no proof of (a)⇒; the (a)⇐ "
              "argument appears misplaced at l.402 inside 'Proof of (b)' with a wrong conclusion symbol (reported on C12). Gap, not a "
              "defect of the statement."),
    checks=["checks/C08_C12_random.py"],
    passes=dict(restate="G nontrivial, Assumption 1: [∀m≥1, G^{(m)}=G^{⊠m}] ⟺ every distinct non-adjacent pair satisfies C1.",
                attack="random instances; trivial G (excluded by hypothesis)",
                proof_steps="(a)⇐ at l.402 OK in content, conclusion mislabelled; (a)⇒ GAP (absent in copy), fillable by m=2 witness",
                hypothesis_ledger="nontrivial: edge for ⇒; Assumption 1: via Prop 5 for G^{⊠m}⊆G^{(m)}",
                cross_statement="uses C08 (needs Assumption 1)"),
    prover_hint="prove",
    prover_note="⇐: Prop 5 + coordinatewise C1 exclusion; ⇒: contrapositive with m=2 on [edge, C2 non-edge].")
R.append(r)

r = nd(); r.update(
    claim_id="C12", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
    category="Invalid inference",
    defect_location="App. B-B, proof of Theorem 1(b), ⇐ direction (l.404-424) and the paragraph l.402",
    exact_quote=Q12,
    evidence=("The statement is true (random check, 298 nontrivial instances, `failures 0`), but the written proof establishes the wrong "
              "inclusions. (1) l.404: Prop. 5 already gives $G^{(m)}\\subseteq G^{\\vee m}$; for (b)⇐ what is needed is "
              "$E(G^{\\vee m})\\subseteq E(G^{(m)})$, yet the proof says it suffices to show $E(G^{(m)})\\subseteq E(G^{\\vee m})$ — Prop. 5 "
              "plus this inclusion yields no equality. The body (l.414-422) then claims that exhibiting $\\mathbf y$ with "
              "$p(\\mathbf x,\\mathbf y)p(\\mathbf x',\\mathbf y)>0$ and $f^{(m)}$ differing shows membership in $E(G^{\\vee m})$; that is the "
              "defining criterion of $E(G^{(m)})$, not of $G^{\\vee m}$. The roles of $G^{(m)}$ and $G^{\\vee m}$ are swapped throughout. "
              "Repair: start from $(\\mathbf x,\\mathbf x')\\in E(G^{\\vee m})$ (gives $k_1\\ge1$) and conclude $\\in E(G^{(m)})$; the "
              "coordinatewise construction then works. (2) l.402, inside 'Proof of (b) ⇒', assumes all non-edges are 'due to condition C1' "
              "(the hypothesis of (a), contrary to what l.400 just showed) and concludes $E(G^{\\vee m})\\subseteq E(G^{(m)})$, whereas the "
              "argument shows non-edges of $G^{\\boxtimes m}$ are non-edges of $G^{(m)}$, i.e. $E(G^{(m)})\\subseteq E(G^{\\boxtimes m})$ — "
              "this is the (a)⇐ argument, misplaced and mislabelled. Content is recoverable, hence minor."),
    checks=["checks/C08_C12_random.py"],
    passes=dict(restate="G nontrivial, Assumption 1: [∀m≥1, G^{(m)}=G^{∨m}] ⟺ every distinct non-adjacent pair satisfies C2.",
                attack="random instances; edgeless G excluded by nontriviality",
                proof_steps=("(b)⇒ l.400 OK; l.402 WRONG (proves (a)⇐; stated conclusion E(G^∨m)⊆E(G^(m)) does not follow); "
                             "l.404 reduction WRONG direction; l.416 construction OK in content (Assumption 1 on equal coords); "
                             "l.420-424 labels swapped"),
                hypothesis_ledger="nontrivial: edge used in ⇒; C2: shared y_i on non-edge coords; Assumption 1: equal coords",
                cross_statement="Prop 5 (C09) already gives the inclusion the proof claims to need"),
    alternate_readings=["Charitable reading: G^{(m)} and G^{∨m} interchanged by typo throughout l.404-424; under it the argument is correct."],
    prover_hint="prove",
    prover_note="⇐: from an OR-edge pick y_i coordinatewise (edge witness / C2 common y / Assumption 1); ⇒: m=2 pair [edge, C1 non-edge] is OR-adjacent with no common y.")
R.append(r)

r = nd(); r.update(
    claim_id="C13", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85,
    evidence=("Statement true for every finite simple graph with $V(G)\\ne\\emptyset$: the repaired construction "
              "$\\mathcal Y=E(G)\\cup\\{y_v: v\\text{ isolated}\\}$, $p(x,e)>0$ iff $x\\in e$, $p(v,y_v)>0$, $f(x,y)=x$ satisfies Assumption 1, "
              "makes all non-edges C1 and gives $G^{(m)}=G^{\\boxtimes m}$; exhaustive check over all graphs on 2,3 vertices (m=1..3) and 4 "
              "vertices (m=1,2): `a_fix_ok 158, a_fix_fail 0`. The paper's own construction (C15) fails on graphs with isolated vertices "
              "or no edges (`a_paper_fail 61`) — defect reported on C15."),
    checks=["checks/C13_C14_constructions.py"],
    passes=dict(restate="∀ finite simple G (V nonempty) ∃ Y,Z,p (pmf, Assumption 1), f with G_f^{(m)}=G^{⊠m} ∀m≥1.",
                attack="isolated vertices, edgeless G, K1",
                proof_steps="proof = C15, defective for isolated vertices; statement survives",
                hypothesis_ledger="implicit: V nonempty",
                cross_statement="Theorem 1 needs nontrivial G; trivial cases covered by l.112"),
    prover_hint="prove",
    prover_note="use Y = E(G) plus a private symbol per isolated vertex, f(x,y)=x; prove directly (avoid Theorem 1's nontriviality).")
R.append(r)

r = nd(); r.update(
    claim_id="C14", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85,
    evidence=("Construction (l.389-398) verified exhaustively: all graphs on 2,3 vertices (m=1..3) and 4 vertices (m=1,2): "
              "`b_ok 158, b_fail 0`. Every $x$ lies in some 2-subset when $|V|\\ge2$, so Assumption 1 holds; the only common $y$ for "
              "$x\\ne x'$ is $\\{x,x'\\}$ and $g$ agrees iff it is a non-edge, so all non-edges are C2. Theorem 1 is invoked without "
              "checking nontriviality, but trivial cases hold by l.112. Edge case $|V|=1$: $\\mathcal Y=\\emptyset$ and no pmf exists; "
              "the statement still holds with a one-symbol $\\mathcal Y$ (minor gap, not reported). The value '1' of $g$ may coincide "
              "with a vertex label; harmless since both sides then equal 1."),
    checks=["checks/C13_C14_constructions.py"],
    passes=dict(restate="∀ finite simple G (V nonempty) ∃ Y,Z,p,g with G_g^{(m)}=G^{∨m} ∀m≥1.",
                attack="all small graphs, |V|=1, complete/edgeless",
                proof_steps="G_g=G OK; all non-edges C2 OK; 'By Theorem 1' GAP for trivial G (covered by l.112) and |V|=1 (Y empty)",
                hypothesis_ledger="Assumption 1 holds for |V|≥2",
                cross_statement="relies on C12 (statement true)"),
    prover_hint="prove",
    prover_note="Y = 2-subsets (plus a dummy symbol if |V|=1); common y for x≠x' is unique; coordinatewise witness argument.")
R.append(r)

r = nd(); r.update(
    claim_id="C15", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="minor",
    category="Missing hypothesis",
    defect_location="App. B-C, proof of Theorem 2(a), l.385-387 (the construction and 'By Theorem 1, ...')",
    exact_quote=Q15,
    missing_hypothesis="G has no isolated vertices (and at least one edge)",
    stated_elsewhere=("Assumption 1 (l.102-104) is standing, but this construction violates it instead of satisfying it; "
                      "Theorem 1 also assumes G nontrivial (l.121), not checked here."),
    counterexample=("G: V={0,1,2}, E={{0,1}}; Y={e}, p(0,e)=p(1,e)=1/2, p(2,e)=0, f(x,y)=x. G_f=G, but (2,0)~(2,1) and "
                    "(0,2)~(1,2) in G^{⊠2} are not edges of G_f^{(2)}. For edgeless G, Y=∅ and no pmf exists."),
    evidence=("`checks/C15_isolated_vertex.py`:\n```\nAssumption 1 holds? False\n|E(G^(2))|= 6  |E(G strong 2)|= 8\n"
              "in strong product but not in G^(2): [((0, 2), (1, 2)), ((2, 0), (2, 1))]\n"
              "Edgeless G=K1 or empty-edge graph: |Y|=0, so sum_{x,y} p = 0 != 1: no pmf\n```\n"
              "The step '$G_f=G$' is correct, but 'By Theorem 1, $G^{(m)}=G^{\\boxtimes m}$' needs Prop. 5's lower inclusion, which needs "
              "Assumption 1; an isolated vertex has $p(x,\\cdot)\\equiv0$, so every sequence containing it is isolated in $G^{(m)}$ while "
              "it is not isolated in $G^{\\boxtimes m}$. Exhaustive check of the construction on small graphs: fails on 61 of 158 "
              "(graph, m) cases, exactly those with an isolated vertex or no edge. Theorem 2(a) itself survives with a repaired "
              "construction (see C13), so severity minor."),
    checks=["checks/C15_isolated_vertex.py", "checks/C13_C14_constructions.py"],
    passes=dict(restate="∀ finite simple G, ∀ pmf p on V×E(G) with p(x,e)>0 ⟺ x∈e, f(x,y)=x: ∀m≥1 G_f^{(m)}=G^{⊠m}.",
                attack="isolated vertex: fails at m=2; edgeless: no pmf",
                proof_steps="G_f=G OK; non-edges C1 OK; 'By Theorem 1' WRONG when Assumption 1 fails or G trivial",
                hypothesis_ledger="Assumption 1 not verified (fails for isolated vertices); nontriviality not verified",
                cross_statement="Theorem 1 / Prop 5 applied outside Assumption 1"),
    prover_hint="refute",
    prover_note="witness: K2 on {0,1} plus isolated vertex 2, m=2, pair (2,0),(2,1).")
R.append(r)

r = nd(); r.update(
    claim_id="C50", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.88,
    evidence=("Tables I-III read from the manuscript images (l.213/217/221; decoded to `checks/table_l*.jpg`). "
              "`checks/C50_tables.py`:\n```\nf G==C5: True nonedge classes: all C1\n  m=2 |E|=100 ==strong:True ==OR:False\n"
              "g G==C5: True nonedge classes: all C2\n  m=2 |E|=200 ==strong:False ==OR:True\n"
              "h G==C5: True nonedge classes: (1,3) C2, others C1\n  m=2 |E|=120 ==strong:False ==OR:False\n```\n"
              "Consistent with l.100, l.119 and Theorem 1. For m=1 all three equal $C_5$, so "
              "'$C_5^{\\boxtimes m}\\ne G_h^{(m)}\\ne C_5^{\\vee m}$' must be read for m≥2 (the m=2 witnesses lift to every m≥2 by "
              "padding with equal coordinates, using Assumption 1). Side note outside this claim: l.226 says the g-graph comes "
              "'From Table I', but g is Table II."),
    checks=["checks/C50_tables.py"],
    passes=dict(restate="G_f=G_g=G_h=C5; G_f^{(m)}=C5^{⊠m}, G_g^{(m)}=C5^{∨m}, G_h^{(m)} strictly between (m≥2).",
                attack="exact computation at m=1,2",
                proof_steps="manual check confirmed by computation",
                hypothesis_ledger="Assumption 1 holds for all three tables",
                cross_statement="l.226 cites Table I for g (should be Table II)"),
    alternate_readings=["'for all m≥1' reading of the ≠ fails at m=1 (uncharitable); 'for m≥2' holds."],
    prover_hint="prove",
    prover_note="finite computation for m=2 plus Theorem 1 for all m.")
R.append(r)

json.dump({"reviews": R}, open(os.path.join(AUD, 'audit', 'adversary_A2.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('written', len(R))
