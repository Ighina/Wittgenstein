import json, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
paper = open(os.path.join(P, 'paper.md'), encoding='utf8').read()
CE = ("Graph $G_k$: triangle $a,b,c$; hubs $h_a,h_b,h_c$ with $h_t\\sim t$; for each $t\\in T$ a set $S_t$ of $k$ spokes, each spoke in $S_t$ adjacent to $t$ and to the two hubs $h_u$, $u\\ne t$. "
      "Adjacency lists ordered by index hubs < spokes < a,b,c. $\\{a,b,c\\}$ is the only triangle, $\\deg(a)=\\deg(b)=\\deg(c)=k+2>x=\\lfloor m^{1/3}\\rfloor$, and $A=N^+(T)=V$. "
      "From a spoke $s\\in S_a$: level 1 = $h_b,h_c,a$ in this order; $h_b$ discovers $b$, $h_c$ discovers $c$, so $b,c$ are on level 2 (Case 2.1 holds: only $a$ of $T$ on level 1) but with parents $h_b\\ne h_c$, neither adjacent to the other endpoint. From hub $h_b$: $a$ and $c$ are discovered by different spokes. "
      "Only $s\\in\\{a,b,c\\}$ detect a triangle.")
EVID = ("`checks/C19_bfsplus_counterexample.py`, `checks/C19_large_k.py`. BFS$^+$'s pseudocode (\"Step 12\") is absent from the manuscript text; Fig. 1(i) shows the rule: same-level edge $uv$ with common parent $p(u)$ gives triangle $\\{p(u),u,v\\}$. Tested that rule plus three more permissive O(1)-per-edge variants (check $p(u)\\sim v$ same level; any level; either parent).\n\n"
        "```\nk=20 n=66 m=186 x=5 triangles=[('a','b','c')] deg(T)=23 |A|=66 lowdeg-vertices-in-a-triangle=[]\n"
        "   rule=sibling / parent_adj_same_level / parent_adj_any / both_parents: s in A detecting a triangle: ['a','b','c'] (3/66)\n"
        "   TD-1: trials=924, P(fail)=(1-3/66)^924 = 2.148e-19  (paper claims <= 1e-30)\n"
        "k=300 n=906 x=13 good=['a','b','c'] P(fail)=9.377e-08\nk=1000 n=3006 x=20 good=['a','b','c'] P(fail)=2.739e-05\n"
        "k=10^6 (formula): P(fail) ~ 3.6e-01\n```\n"
        "Phase I finds nothing (no low-degree vertex lies in a triangle), and Phase II succeeds only if a sample hits one of 3 of $n$ vertices; failure probability $(1-3/n)^{\\lceil 70n/x\\rceil}\\approx e^{-210/x}\\to 1$.")
CHK = ["checks/C19_bfsplus_counterexample.py", "checks/C19_large_k.py"]
reviews = []


def R(**kw):
    base = dict(error_detected=False, severity=None, category=None, defect_location=None, exact_quote=None,
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
                alternate_readings=[], new_claim_suggested=None)
    base.update(kw)
    reviews.append(base)


R(claim_id="C07", outcome="PROOF_DEFECT", error_detected=True, confidence=0.88, severity="critical", category="Invalid inference",
  defect_location="proof of Theorem 2, Analysis, Case 2.1 (l. 112-114), inherited via C15/C19",
  exact_quote="and whose probability of error is at most 10^(−30).",
  evidence="The correctness half of the proof rests on C15 (if $s\\in A$ then BFS$^+(s)$ finds a triangle), whose Case 2.1 is false: see C19. On the graph family $G_k$, TRIANGLE-DETECTION-1 (with BFS$^+$ as in Fig. 1(i), or any of three O(1)-per-edge parent-based variants) succeeds only when a sampled vertex is one of $a,b,c$, so its error probability is $\\approx e^{-210/x}$, e.g. $2.7\\cdot10^{-5}$ at $n=3006$ and $\\approx 0.36$ at $n\\approx3\\cdot10^6$, not $\\le10^{-30}$. The same applies to TD-2 and to the $O(m^{4/3})$ algorithms derived via Lemma 1. The existence statement of Theorem 2 is not refuted (it would be a major result); it is left unproven.\n\n" + EVID,
  counterexample="Against the paper's algorithm, not the bare existence statement: " + CE, checks=CHK,
  passes={"restate": "Exists randomized one-sided-error triangle detector with time O(m^{2/3}n), O(mn^{1/2}), O(m^{4/3}), error <= 1e-30.",
          "attack": "Built G_k where TD-1 fails w.p. ~e^{-210/x}.",
          "proof_steps": "Phase I (C08) OK; |A|>=x and sampling bound (C09-C14) OK; C15 WRONG via C19 (Case 2.1); Case 1, 2.2 OK; time analysis not in this batch.",
          "hypothesis_ledger": "BFS+ detection rule never defined in the text (Step 12 pseudocode missing); proof uses the unstated property that b,c are discovered from a.",
          "cross_statement": "Fig. 1(i) rule (common parent) vs Case 2.1 claim that b,c are detected scanning b: inconsistent when b,c have other level-1 parents."},
  alternate_readings=["BFS+ rule = sibling rule of Fig. 1(i): fails on G_k.",
                      "Any O(1)-per-scanned-edge rule testing adjacency of parents: fails on G_k (3 variants tested).",
                      "A rule testing for any common previous-level neighbour of a same-level edge would detect T but costs more than O(m) per BFS, breaking the O(mn/x) Phase II bound."],
  prover_hint="unclear", prover_note="Existence claim is of open-problem strength; the paper's algorithm is refuted by G_k, so the proof as written cannot be completed.")
R(claim_id="C08", outcome="NO_DEFECT_FOUND", confidence=0.85,
  evidence="Step 3 enumerates all triangles through each vertex of degree $\\le x$ (all $\\binom{\\deg v}{2}$ neighbour pairs with adjacency-matrix tests). If some vertex of $T$ has low degree, the loop reaches it (unless it halted earlier with another triangle), so a triangle is returned. Literal reading 'T is found' is too strong (step 3 may return a different triangle, or halt earlier), but the conclusion the proof needs, 'a triangle is found in Phase I', holds.",
  passes={"restate": "If T has a vertex with deg<=x, Phase I returns some triangle.", "attack": "Only issue: returned triangle may differ from T; harmless.",
          "proof_steps": "OK", "hypothesis_ledger": "none needed", "cross_statement": "Consistent with low-degree definition deg<=x (l. 74) and step 2."},
  alternate_readings=["'T is found' literally: false if another triangle is returned first; charitable 'a triangle is found': true."],
  prover_hint="prove", prover_note="Exhaustive check of neighbour pairs of a low-degree v in T sees the other two T-vertices.")
R(claim_id="C15", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="critical", category="Counterexample",
  defect_location="Analysis, l. 101-122; failing subcase Case 2.1 (l. 112-114)",
  exact_quote="It remains to show that if s ∈ A then BFS⁺(s) finds a triangle in G (not necessarily T, unless",
  evidence="False as stated for BFS$^+$ with the Fig. 1(i) detection rule (and three permissive O(1)-per-edge variants). In $G_k$ every vertex is in $A=N^+(T)$, yet BFS$^+(s)$ detects a triangle only for $s\\in\\{a,b,c\\}$. The failing case is Case 2.1 (C19).\n\n" + EVID,
  counterexample=CE, checks=CHK,
  passes={"restate": "G has triangle T={a,b,c}, s in N+(T) => BFS+(s) reports a triangle.", "attack": "G_k: 3k+3 of 3k+6 vertices of A fail.",
          "proof_steps": "Case 1 OK; Case 2 WLOG OK; Case 2.1 level claim OK, detection WRONG; Case 2.2 OK.",
          "hypothesis_ledger": "Proof implicitly uses that b and c are children of a in the BFS tree; never stated or proved.",
          "cross_statement": "Rule of Fig. 1(i) requires a common parent; Case 2.1 does not guarantee it."},
  alternate_readings=["Under any rule that detects a same-level edge uv only when p(u) or p(v) closes a triangle, the claim fails; a rule checking all common neighbours would work but is not O(m)."],
  prover_hint="refute", prover_note="Witness G_3 (15 vertices): s = spoke of a with list (h_b, h_c, a); BFS tree puts b under h_b and c under h_c.")
R(claim_id="C16", outcome="NO_DEFECT_FOUND", confidence=0.85,
  evidence="With $s=a$, $b,c\\in N(a)$ are on level 1 with parent $a$; when $b$ is scanned, $c$ is already discovered on the same level with the same parent and $bc\\in E$, so the Fig. 1(i) rule fires. Script confirms $s\\in\\{a,b,c\\}$ always detects in $G_k$.",
  checks=["checks/C19_bfsplus_counterexample.py"],
  passes={"restate": "s in T => detection.", "attack": "no failure possible: all level-1 vertices are children of the root.",
          "proof_steps": "OK", "hypothesis_ledger": "needs the rule to fire on a sibling edge; true for Fig. 1(i).", "cross_statement": "consistent"},
  prover_hint="prove", prover_note="All level-1 vertices have parent s, so the sibling rule fires on edge bc.")
R(claim_id="C17", outcome="NO_DEFECT_FOUND", confidence=0.9,
  evidence="$s\\in N^+(T)\\setminus T$ implies $s\\in N(T)$, i.e. $s$ is adjacent to some vertex of $T$, renamed $a$ by symmetry of $T$; then $a$ is at distance 1. The later 'say a and b' in Case 2.2 is compatible.",
  passes={"restate": "s in A minus T => some t in T adjacent to s; t on level 1.", "attack": "none", "proof_steps": "OK", "hypothesis_ledger": "-", "cross_statement": "WLOG consistent with Case 2.2"},
  prover_hint="prove", prover_note="Unfold N+(U) = U ∪ N(U).")
R(claim_id="C18", outcome="NO_DEFECT_FOUND", confidence=0.9,
  evidence="If $s\\notin T$, $s\\sim a$ and $s\\not\\sim b,c$, then $b,c\\ne s$, are not at distance 1, and are adjacent to $a$ at distance 1, so they are at distance 2 = BFS level 2. True; note that this level claim does not give $p(b)=p(c)=a$ (see C19).",
  passes={"restate": "dist(s,b)=dist(s,c)=2.", "attack": "holds in all instances incl. G_k", "proof_steps": "OK", "hypothesis_ledger": "simple graph, s not in T", "cross_statement": "-"},
  prover_hint="prove", prover_note="BFS level = distance; 1 < dist <= dist(s,a)+1 = 2.")
R(claim_id="C19", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="critical", category="Invalid inference",
  defect_location="Analysis, Case 2.1, l. 113-114",
  exact_quote="detected while scanning the adjacency list of b. Refer to Fig. 1 (iii).",
  evidence="Case 2.1 only establishes that $b,c$ lie on level 2; it does not establish that both are discovered from $a$. If other level-1 vertices adjacent to $b$ (resp. $c$) are scanned before $a$, then $p(b)\\ne a$, $p(c)\\ne a$, $p(b)\\ne p(c)$, and Fig. 1(iii)'s picture ($b,c$ children of $a$) does not occur; the Fig. 1(i) sibling rule does not fire on edge $bc$, nor does checking $p(b)\\sim c$ or $p(c)\\sim b$.\n\n" + EVID,
  counterexample=CE, checks=CHK,
  passes={"restate": "Case 2.1 => BFS+ detects {a,b,c} while scanning b.", "attack": "G_k, s in S_a: b has parent h_b, c has parent h_c; no detection.",
          "proof_steps": "level claim OK; 'detected' WRONG (assumes p(b)=p(c)=a).",
          "hypothesis_ledger": "unstated assumption: a is scanned before any other level-1 neighbour of b or c.",
          "cross_statement": "Fig. 1(iii) depicts b, c as children of a; not guaranteed."},
  alternate_readings=["Sibling rule (Fig. 1(i)): fails.", "Parent-adjacency rules: fail.", "Common-neighbour search on same-level edges: would succeed but not O(m) per BFS."],
  prover_hint="refute", prover_note="Witness G_3 with s a spoke of a whose adjacency list is (h_b, h_c, a).")
R(claim_id="C20", outcome="NO_DEFECT_FOUND", confidence=0.85,
  evidence="$a,b$ on level 1 means $sa,sb\\in E$; both are children of root $s$; with $ab\\in E$ the sibling rule fires when $a$ is scanned ($b$ already discovered by $s$). Remark 'does not occur if T is the only triangle' is correct since $\\{s,a,b\\}$ would be a second triangle.",
  passes={"restate": "s~a, s~b, a~b => {s,a,b} detected.", "attack": "none", "proof_steps": "OK", "hypothesis_ledger": "-", "cross_statement": "consistent with Fig. 1(iv)"},
  prover_hint="prove", prover_note="Level-1 vertices are children of s; sibling rule fires on ab.")
for r in reviews:
    if r['exact_quote']:
        assert r['exact_quote'] in paper, r['claim_id']
json.dump({"reviews": reviews}, open(os.path.join(P, 'math-audit-v5-bal', 'audit', 'adversary_adv1.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print("ok", len(reviews))
