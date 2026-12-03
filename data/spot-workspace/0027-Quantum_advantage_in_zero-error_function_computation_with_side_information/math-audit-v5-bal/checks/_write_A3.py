import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(base, "..", "paper.md"), encoding="utf-8").read()


def R(cid, outcome, err, conf, hint, note, evidence, passes, checks, **kw):
    d = dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=None,
             category=None, defect_location=None, exact_quote=None, evidence=evidence,
             missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=checks,
             passes=passes, alternate_readings=[], prover_hint=hint, prover_note=note,
             new_claim_suggested=None)
    d.update(kw)
    return d


q19 = "Proposition 8. \\(\\xi(G) \\leq \\chi(G)\\)."
assert q19 in paper

rev = [
    R("C16", "NO_DEFECT_FOUND", False, 0.93, "prove",
      "Take an optimal rep of G; non-adjacent in H implies non-adjacent in G, so it is a rep of H; sInf is antitone in the feasible set.",
      "Proof (l. 430-432) is correct: $E(G)\\subseteq E(H)$ gives non-adjacent-in-$H$ $\\Rightarrow$ non-adjacent-in-$G$ $\\Rightarrow$ orthogonal. Random check of the rep transfer in `checks/C16_C18_products.py`: `violations: 0`.",
      {"restate": "V(G)=V(H), E(G)⊆E(H) ⇒ ξ(H) ≤ ξ(G); ξ = min dim of unit vectors with distinct non-adjacent ⇒ orthogonal.",
       "attack": "Edgeless G ⊆ complete H: ξ(H)=1 ≤ n=ξ(G). Equal graphs trivial. No failure.",
       "proof_steps": "rep of G is rep of H: OK; hence ξ(H) ≤ ξ(G): OK.",
       "hypothesis_ledger": "G ⊆ H used for V(G)=V(H) and for edge containment. Finiteness only guarantees a rep exists (dim |V| works).",
       "cross_statement": "Same argument as Prop 9 for ϑ. Def. 4 must be read with 'distinct' non-adjacent vertices."},
      ["checks/C16_C18_products.py"],
      alternate_readings=["Def. 4 literally says 'non-adjacent vertices'; it must mean distinct vertices (a unit vector is not orthogonal to itself). The claim is true under that reading."]),
    R("C17", "NO_DEFECT_FOUND", False, 0.92, "prove",
      "Show strong ≤ OR edge-wise (a strong edge between distinct pairs has a distinct, hence adjacent, coordinate), then apply C16.",
      "$G\\boxtimes H\\subseteq G\\vee H$ holds; checked on 200 random pairs (`checks/C16_C18_products.py`, `violations: 0`). Note Prop 1 (l. 90) states $G\\boxtimes H = G\\lor H$, which is false in general (e.g. $G=K_2$, $H=\\overline{K_2}$: the strong product has 2 edges, the OR product 4) and is evidently a typo for $\\subseteq$; the proof of Prop 7 uses only the inclusion, which is true. Route Prop 1 separately.",
      {"restate": "ξ(G∨H) ≤ ξ(G⊠H) for finite simple G, H.",
       "attack": "K1 factor, edgeless or complete factors: inclusion holds, inequality holds.",
       "proof_steps": "G⊠H ⊆ G∨H: OK (true; Prop 1 states it with '=' typo); Prop 6: OK.",
       "hypothesis_ledger": "finiteness only.",
       "cross_statement": "Relies on the inclusion, not on Prop 1's literal equality (false)."},
      ["checks/C16_C18_products.py"]),
    R("C18", "NO_DEFECT_FOUND", False, 0.9, "prove",
      "Tensor optimal reps; a distinct non-adjacent pair in G⊠H has a coordinate that is distinct and non-adjacent, giving a zero factor in the inner product.",
      "Tensor-product argument (l. 438-445) is correct since $\\langle a\\otimes b, a'\\otimes b'\\rangle=\\langle a,a'\\rangle\\langle b,b'\\rangle$. Minor gap: the proof says 'we assume $(g_1,g_2)\\notin E(G)$' without also requiring $g_1\\neq g_2$; the correct case split is that non-adjacency of distinct pairs in $G\\boxtimes H$ means some coordinate is distinct and non-adjacent. Fillable. Random check: tensor of clique-cover reps is a rep of $G\\boxtimes H$ on 200 instances, `violations: 0`.",
      {"restate": "ξ(G⊠H) ≤ ξ(G)ξ(H).",
       "attack": "Edgeless G,H: ξ = nm (equality). Complete: 1. No failure.",
       "proof_steps": "tensor map unit-norm: OK; WLOG (g1,g2)∉E(G): GAP (needs g1≠g2; fillable); orthogonality: OK.",
       "hypothesis_ledger": "finiteness only.",
       "cross_statement": "Consistent with C17 and with the ϑ analogue (Lemma 2)."},
      ["checks/C16_C18_products.py"]),
    R("C19", "COUNTEREXAMPLE", True, 0.95, "refute",
      "Witness: edgeless graph on Fin 2 (⊥): χ=1 but any rep needs 2 orthonormal vectors, so ξ=2; the correct bound is ξ(G) ≤ χ(Ḡ).",
      "With the paper's own Definition 4 (l. 138: *non-adjacent* vertices get orthogonal unit vectors), the natural bound is $\\xi(G)\\le\\chi(\\overline G)$ (clique cover), not $\\xi(G)\\le\\chi(G)$. Counterexample: $G=\\overline{K_2}$ (two vertices, no edge). $\\chi(G)=1$; the two vertices are distinct and non-adjacent, so their unit vectors must be orthogonal, forcing dimension $\\ge 2$; hence $\\xi(G)=2>1$. More generally $\\xi(\\overline{K_n})=n$ and $\\chi(\\overline{K_n})=1$.\n\nScript `checks/C19_xi_vs_chi.py`:\n```\nedgeless n=2: chi=1, standard basis is rep in dim 2: True, any rep is an orthonormal set of size 2 so xi=2 > chi\nedgeless n=3: chi=1, standard basis is rep in dim 3: True, any rep is an orthonormal set of size 3 so xi=3 > chi\n```\nCross-statement: Lemma 1 ($\\alpha\\le\\vartheta$) + Lemma 3 ($\\vartheta\\le\\xi$) + Prop 8 would give $\\alpha(G)\\le\\chi(G)$ for every graph, which fails for $\\overline{K_2}$ ($\\alpha=2$, $\\chi=1$). No proof of Prop 8 is present (Appendix C, titled 'Proofs of Proposition 6-8', contains only Props 6-7 in this copy). The application to $C_5$ products in Sec. VI may survive because $C_5$ is self-complementary, but the general statement is false.",
      {"restate": "For every finite simple G: ξ(G) ≤ χ(G), with ξ under non-adjacent ⇒ orthogonal.",
       "attack": "Edgeless graph on n ≥ 2 vertices: χ=1, ξ=n. Fails.",
       "proof_steps": "No proof in this copy (Appendix C contains only Props 6 and 7).",
       "hypothesis_ledger": "No stated hypothesis (finite, simple) excludes edgeless graphs; Assumption 1 concerns p_XY; nontriviality (A4) is only for Theorem 1.",
       "cross_statement": "Contradicts Lemma 1 + Lemma 3 (would force α ≤ χ). Prop 8 is the correct statement only under the other convention (adjacent ⇒ orthogonal) that footnote 3 sets aside: the paper mixes conventions."},
      ["checks/C19_xi_vs_chi.py"],
      severity="critical", category="Counterexample",
      defect_location="Proposition 8, Sec. V (l. 148)", exact_quote=q19,
      counterexample="G = edgeless graph on 2 vertices: χ(G)=1, ξ(G)=2.",
      alternate_readings=["Under the complement convention (adjacent ⇒ orthogonal) ξ(G) ≤ χ(G) is true, but the paper fixes the non-adjacent convention in Def. 4 and footnote 3, and Prop 6, Prop 7 and Lemma 3 are true only in that convention. Under it Prop 8 is false; the correct statement is ξ(G) ≤ χ(Ḡ)."]),
    R("C20", "NO_DEFECT_FOUND", False, 0.9, "prove",
      "The feasible set for ϑ(H) contains the one for ϑ(G) (C16 argument), so the min is no larger.",
      "Proof (App. D-B) is the same rep transfer as Prop 6 and is correct. Numerical ϑ via the eigenvalue characterisation on 25 random graphs: adding an edge never increased ϑ (`checks/C20_C23_theta.py`, `violations: []`).",
      {"restate": "G ⊆ H ⇒ ϑ(H) ≤ ϑ(G).",
       "attack": "Edgeless (ϑ=n) vs complete (ϑ=1): consistent.",
       "proof_steps": "rep of G is rep of H: OK; min over a larger set: OK; attainment of the min assumed: GAP, fillable (compactness, dimension ≤ n suffices).",
       "hypothesis_ledger": "G ⊆ H used.",
       "cross_statement": "Same convention as Def 4/5; consistent."},
      ["checks/C20_C23_theta.py"]),
    R("C21", "NO_DEFECT_FOUND", False, 0.92, "unclear",
      "Standard (Lovász 1979): for an independent set S, Σ_{i∈S}|⟨c,φ(i)⟩|² ≤ ‖c‖² = 1 by Bessel; ϑ is not in Mathlib.",
      "Standard result; the complex version holds by the same Bessel-inequality argument. Numerical: α ≤ ϑ held on all tested graphs including products (`checks/C20_C23_theta.py`).",
      {"restate": "α(G) ≤ ϑ(G).", "attack": "Edgeless: α=ϑ=n. C5: 2 ≤ √5.",
       "proof_steps": "cited, no proof in paper.", "hypothesis_ledger": "none",
       "cross_statement": "Def 5 convention (non-adjacent orthogonal) matches Lovász's."},
      ["checks/C20_C23_theta.py"]),
    R("C22", "NO_DEFECT_FOUND", False, 0.88, "unclear",
      "ϑ(G⊠H)=ϑ(G)ϑ(H) is Lovász Thm 7; ϑ(G∨H) ≤ ϑ(G⊠H) by Prop 9; ≥ ϑ(G)ϑ(H) by tensoring dual reps (complement of G∨H is Ḡ⊠H̄).",
      "Known: ϑ is multiplicative under both the strong and the disjunctive (OR) product. Numerical (`checks/C20_C23_theta.py`): $\\vartheta(C_5)=2.23625$ (vs $\\sqrt5=2.23607$), $\\vartheta(C_5\\boxtimes C_5)=5.0007$, $\\vartheta(C_5\\vee C_5)=5.0004$; over 25 random pairs, $\\max|\\vartheta(\\text{prod})-\\vartheta(G)\\vartheta(H)|=4.9\\cdot10^{-4}$ (optimiser tolerance) for both products. The sentence 'Lovász proved that ϑ(G)ϑ(H) ≤ ϑ(G ⊠ H) ≤ ϑ(G)ϑ(H)' is garbled wording, not a mathematical error. The Appendix D-C proof is not in this copy.",
      {"restate": "ϑ(G∨H) = ϑ(G⊠H) = ϑ(G)ϑ(H).",
       "attack": "Edgeless, complete, C5 products, random small graphs: all equal numerically.",
       "proof_steps": "cited; App. D-C absent.", "hypothesis_ledger": "finite simple graphs",
       "cross_statement": "Consistent with Prop 9 and G⊠H ⊆ G∨H."},
      ["checks/C20_C23_theta.py"]),
    R("C23", "NO_DEFECT_FOUND", False, 0.88, "unclear",
      "From a d-dim rep φ take ψ=φ⊗φ̄ and handle c=d^{-1/2}Σe_i⊗e_i: |⟨c,ψ(v)⟩|²=1/d for all v, so ϑ ≤ d.",
      "True in the paper's convention: $\\xi_{paper}(G)=\\xi_{std}(\\overline G)\\ge\\vartheta(G)$ is the known bound. Construction verified in `checks/C23_theta_le_xi.py` on a 3-dim rep of $C_5$: ψ is a rep and $1/|\\langle c,\\psi(v)\\rangle|^2=3$ for all $v$. The Appendix D-D proof is not in this copy. Lemma 3 is consistent with Lemma 1; it is Prop 8 (C19) that conflicts with them.",
      {"restate": "ϑ(G) ≤ ξ(G), ξ with non-adjacent ⇒ orthogonal.",
       "attack": "Edgeless: n ≤ n. Complete: 1 ≤ 1. C5: √5 ≤ 3.",
       "proof_steps": "appendix absent; the standard tensor-square argument fills it.",
       "hypothesis_ledger": "none", "cross_statement": "Def 4 and Def 5 share a convention; consistent with Lemma 1."},
      ["checks/C23_theta_le_xi.py"]),
]
with open(os.path.join(base, "audit", "adversary_A3.json"), "w", encoding="utf-8") as fh:
    json.dump({"reviews": rev}, fh, ensure_ascii=False, indent=1)
print("ok", len(rev))
