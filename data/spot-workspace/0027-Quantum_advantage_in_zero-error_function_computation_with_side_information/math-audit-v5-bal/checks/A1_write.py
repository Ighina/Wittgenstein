import json, os
here = os.path.dirname(os.path.abspath(__file__))
audit = os.path.join(here, '..', 'audit')
paper = open(os.path.join(here, '..', '..', 'paper.md'), encoding='utf-8').read()


def R(cid, outcome, err, conf, sev, cat, loc, quote, ev, checks, passes, hint, note,
      alt=None, cex=None, mh=None, se=None, nc=None):
    if quote:
        assert quote in paper, quote
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf,
                severity=sev, category=cat, defect_location=loc, exact_quote=quote,
                evidence=ev, missing_hypothesis=mh, stated_elsewhere=se, counterexample=cex,
                checks=checks, passes=passes, alternate_readings=alt or [],
                prover_hint=hint, prover_note=note, new_claim_suggested=nc)


rv = []
rv.append(R("C01", "NO_DEFECT_FOUND", False, 0.95, None, None, None, None,
 "Exact check (`checks/C01_pentagon.py`): $\\sum p=1$; edge set computed from Definition 1 is `[(0,1),(0,4),(1,2),(2,3),(3,4)]` = $C_5$; $p(0,1)p(1,1)=1/100$ as stated. Consecutive $x,x+1$ share $y=x+1$ with $f(x,x+1)=0\\ne 1=f(x+1,x+1)$; non-consecutive pairs share no $y$ of positive mass.",
 ["checks/C01_pentagon.py"],
 {"restate": "X=Y=Z_5, p(x,y)=1/10 iff y in {x,x+1}, f=[x=y]; G_f = C_5.",
  "attack": "exhaustive over all 10 pairs, exact arithmetic",
  "proof_steps": "single computation OK",
  "hypothesis_ledger": "pmf valid; Assumption 1 holds (each x has 2 y's)",
  "cross_statement": "consistent with Def. 1 and Fig. 1"},
 "prove", "decide: finite check of all pairs over Fin 5 (decide / fin_cases)."))
rv.append(R("C02", "COUNTEREXAMPLE", True, 0.95, "critical", "Counterexample", "Proposition 1 (l. 90)",
 "Proposition 1. \\(G \\boxtimes H = G \\lor H\\).",
 "By the paper's own Definition 3 (l. 68-84), for $u_1\\ne u_2$, $v_1\\ne v_2$ the strong product needs $u_1u_2\\in E(G)$ **and** $v_1v_2\\in E(H)$; the OR product needs **or**. Witness: $G=K_2$ on $\\{0,1\\}$, $H=\\overline{K_2}$ (two isolated vertices). Then $((0,0),(1,1))\\in E(G\\lor H)$ (since $01\\in E(G)$) but $\\notin E(G\\boxtimes H)$ (since $v_1\\ne v_2$ and $01\\notin E(H)$). Script `checks/C02_strong_vs_or.py`:\n```\nG=K2,H=2 isolated: |E(strong)|= 2 |E(OR)|= 4\nOR-only edges: [((0, 1), (1, 0)), ((1, 1), (0, 0))]\nstrong subset of OR: True\nC5: |E strong|= 100 |E OR|= 200 subset True\nrandom: strong not subset of OR count: 0\n```\nOnly the inclusion $G\\boxtimes H\\subseteq G\\lor H$ holds. The equality also contradicts the paper elsewhere: combined with Prop. 3 it would force $\\alpha(C_5\\boxtimes C_5)=\\alpha(C_5\\lor C_5)=4$, whereas $\\alpha(C_5\\boxtimes C_5)=5$; Prop. 5's sandwich, Theorem 1(a)/(b) and the abstract separate $G^{\\boxtimes m}$ from $G^{\\lor m}$, which would be vacuous under equality. No proof is given (Appendix A only proves Prop. 3). Almost certainly a typo for $\\subseteq$, but the printed statement is false.",
 ["checks/C02_strong_vs_or.py", "checks/A1_graphlib.py"],
 {"restate": "for all simple G,H: E(G strong H) = E(G OR H) on V(G)xV(H).",
  "attack": "K2 x edgeless-2 breaks it; C5 x C5 has 100 vs 200 edges",
  "proof_steps": "no proof given (Appendix A omits it)",
  "hypothesis_ledger": "only 'simple graphs'; fails whenever E(G) nonempty and H has two distinct non-adjacent vertices",
  "cross_statement": "inconsistent with Prop. 3 on C5 (alpha 4 vs 5), with Prop. 4/5 inequalities and Theorem 1"},
 "refute", "witness G=K2 (top on Fin 2), H=bot on Fin 2: ((0,0),(1,1)) adjacent in OR, not in strong. Inclusion version is provable.",
 alt=["Read as G strong H subset of G OR H (intended): true, matches Prop. 4 and Prop. 5."],
 cex="G = K_2 on {0,1}, H = edgeless graph on {0,1}; pair ((0,0),(1,1))."))
rv.append(R("C03", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
 "Printed statement (with $H_1$ twice) is trivially true ($H_1\\cup H_1=H_1$); it is a typo for $H_2$ (l. 88 introduces $H_2$). Intended $G\\boxtimes(H_1\\cup H_2)=G\\boxtimes H_1\\cup G\\boxtimes H_2$ holds: an edge $((u_1,v_1),(u_2,v_2))$ on the left has $u_1=u_2$ or $u_1u_2\\in E(G)$, and $v_1=v_2$ or $v_1v_2\\in E(H_1)\\cup E(H_2)$; if $v_1v_2\\in E(H_i)$ it lies in $G\\boxtimes H_i$; if $v_1=v_2$ then $v_1\\in V(H_i)$ for some $i$ and it lies in $G\\boxtimes H_i$. Converse by monotonicity. Holds even with different vertex sets. `checks/C03_C07_props.py`: 250 random instances on a common vertex set, 0 failures.",
 ["checks/C03_C07_props.py"],
 {"restate": "G strong (H1 u H2) = (G strong H1) u (G strong H2).",
  "attack": "random small graphs; different vertex sets by hand",
  "proof_steps": "none given; direct edge chase OK",
  "hypothesis_ledger": "simple graphs suffice",
  "cross_statement": "not used elsewhere by name"},
 "prove", "ext on adjacency; case split on v1=v2 vs edge in H1 or H2.",
 alt=["Literal (H1 twice): trivially true", "Intended (H2): true"]))
rv.append(R("C04", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
 "Proof (l. 376-381): $S_1\\times S_2$ independent in $G\\lor H$ (OR adjacency needs a G- or H-edge between coordinates) -- OK. Projections $S_g,S_h$ independent: if $g_1\\ne g_2$ are G-adjacent then $(g_1,h_1)\\sim(g_2,h_2)$ in $G\\lor H$ in every case of Def. 3 -- OK. Unstated but trivial: $S\\subseteq S_g\\times S_h$, hence $|S|\\le|S_g||S_h|\\le\\alpha(G)\\alpha(H)$ -- GAP, filled immediately. Script: 250 random instances, 0 failures.",
 ["checks/C03_C07_props.py"],
 {"restate": "finite G,H: alpha(G OR H) = alpha(G) alpha(H).",
  "attack": "edgeless, complete, random graphs up to 3x3",
  "proof_steps": ">=: OK; S_g independent: OK; S subset S_g x S_h: GAP (trivial)",
  "hypothesis_ledger": "finiteness",
  "cross_statement": "consistent with Def. 3; contradicts Prop. 1's equality (see C02)"},
 "prove", "product set for >=, projections and card_product for <=."))
rv.append(R("C05", "NO_DEFECT_FOUND", False, 0.93, None, None, None, None,
 "$S_1\\times S_2$ is independent in $G\\boxtimes H$: two distinct elements differ in some coordinate, where they are distinct and non-adjacent, so the strong-adjacency condition fails. Proof l. 383 OK. Script: 0 failures in 250 instances.",
 ["checks/C03_C07_props.py"],
 {"restate": "alpha(G) alpha(H) <= alpha(G strong H).", "attack": "random small graphs",
  "proof_steps": "single step OK", "hypothesis_ledger": "finite", "cross_statement": "OK"},
 "prove", "product of maximum independent sets is independent; card_product."))
rv.append(R("C06", "NO_DEFECT_FOUND", False, 0.93, None, None, None, None,
 "Follows from $G\\boxtimes H\\subseteq G\\lor H$ (the true inclusion, verified in `checks/C02_strong_vs_or.py`) and monotonicity of $\\chi$ under spanning subgraphs. No proof is printed, but it is immediate. 0 failures in 250 random instances.",
 ["checks/C03_C07_props.py", "checks/C02_strong_vs_or.py"],
 {"restate": "chi(G strong H) <= chi(G OR H).", "attack": "random graphs",
  "proof_steps": "inclusion + monotonicity OK", "hypothesis_ledger": "finite",
  "cross_statement": "needs only the inclusion, not Prop. 1's false equality"},
 "prove", "chromaticNumber monotone along G <= H (Coloring via the identity hom)."))
rv.append(R("C07", "NO_DEFECT_FOUND", False, 0.93, None, None, None, None,
 "Product colouring $(c_G(u),c_H(v))$ is proper for $G\\lor H$: adjacency requires a G-edge or an H-edge between coordinates, so one colour component differs. 0 failures in 250 random instances.",
 ["checks/C03_C07_props.py"],
 {"restate": "chi(G OR H) <= chi(G) chi(H).", "attack": "random graphs incl. edgeless/complete",
  "proof_steps": "none printed; product colouring OK", "hypothesis_ledger": "finite (or ENat arithmetic)",
  "cross_statement": "OK"},
 "prove", "colouring into Fin a x Fin b; mind ENat multiplication if chromaticNumber is ENat."))
rv.append(R("C10", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
 "Edgeless: $G^{(m)}\\subseteq G^{\\lor m}$ and the OR power of an edgeless graph is edgeless (also directly: an edge of $G^{(m)}$ yields a coordinate $j$ with $f$ differing and a common positive $y_j$, i.e. an edge of $G$). Complete: $G^{\\boxtimes m}\\subseteq G^{(m)}$ (Prop. 5; uses Assumption 1 for coordinates with $x_i=x'_i$), and the strong power of a complete graph is complete. So all three coincide in both cases. Brute force (`checks/C10_trivial.py`, random pmf/f satisfying Assumption 1, m=2): `{'edgeless': [385, 0], 'complete': [281, 0]}` (tested, failures).",
 ["checks/C10_trivial.py"],
 {"restate": "G edgeless => G^{strong m}=G^{(m)}=G^{OR m} edgeless; G complete => all complete.",
  "attack": "random instances with Assumption 1, m=2",
  "proof_steps": "edgeless via upper sandwich OK; complete via lower sandwich OK (needs Assumption 1)",
  "hypothesis_ledger": "Assumption 1 (l. 104) needed in the complete case; stated as standing",
  "cross_statement": "uses only the Prop. 5 inclusions (C08/C09)"},
 "prove", "edgeless: direct from definition; complete: per-coordinate choice of y via Assumption 1.",
 se="Assumption 1, l. 102-104 (standing for the rest of the paper)."))
json.dump({"reviews": rv}, open(os.path.join(audit, 'adversary_A1.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", len(rv))
