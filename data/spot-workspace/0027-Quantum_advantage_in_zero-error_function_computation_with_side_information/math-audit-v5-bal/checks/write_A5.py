import json, os
AUD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(AUD, "..", "paper.md"), encoding="utf8").read()
R = []


def rv(**k):
    base = dict(missing_hypothesis=None, stated_elsewhere=None, counterexample=None,
                alternate_readings=[], new_claim_suggested=None)
    base.update(k)
    if base["exact_quote"] is not None:
        assert base["exact_quote"] in paper, base["claim_id"]
    R.append(base)


rv(claim_id="C30", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.95, severity=None, category=None,
   defect_location=None, exact_quote=None,
   evidence="$\\{x\\in\\mathbb Z_5: x\\ge 4\\}=\\{4\\}$; with Def. 6 adjacency ($g-h\\in S$ or $h-g\\in S$) this is $g-h\\equiv\\pm1$, the labelled pentagon $0-1-2-3-4-0$. Script: `C30 Cay(Z5,{4}) == C5 (labelled): True`.",
   checks=["checks/C30_37_cayley.py"],
   passes={"restate": "Cay(Z5,{4}) equals C5 (as labelled graphs on Z5).", "attack": "brute force over all 10 pairs",
           "proof_steps": "single fact, OK",
           "hypothesis_ledger": "Def. 6 symmetrised adjacency (l. 272, 299; l. 299 has typo 'ah^{-1}' for 'gh^{-1}')",
           "cross_statement": "consistent with C31"},
   alternate_readings=["If Cayley adjacency were only g-h in S (directed), the graph would be a directed 5-cycle; Def. 6 symmetrises, so the claim holds."],
   prover_hint="prove", prover_note="decide: Fin 5 finite, ext over pairs and decide.")

rv(claim_id="C31", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.95, severity=None, category=None,
   defect_location=None, exact_quote=None,
   evidence="$T\\cup(-T)=\\{x: x_1\\in\\{1,4\\}\\text{ or }x_2\\in\\{1,4\\}\\}$, exactly OR-product adjacency of $C_5\\vee C_5$. Script: `C31 Cay(Z5^2,T) == C5 v C5: True` (200 edges).",
   checks=["checks/C30_37_cayley.py"],
   passes={"restate": "C5∨C5 = Cay(Z5^2,T), T={x1=4 or x2=4}.", "attack": "exhaustive over 300 pairs",
           "proof_steps": "follows from C30 coordinatewise, OK", "hypothesis_ledger": "none",
           "cross_statement": "OR product def l. 78-84 equals 'G.Adj or H.Adj'"},
   prover_hint="prove", prover_note="decide on Fin 5 × Fin 5 after unfolding fromRel.")

rv(claim_id="C32", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.95, severity=None, category=None,
   defect_location=None, exact_quote=None,
   evidence="$T\\subseteq S$ (if $x_1\\ge4$ or $x_2\\ge4$ then $x_1+x_2\\ge4$ in $\\mathbb N$), and Cayley graphs are monotone in the connection set. Script: `C32 E(C5vC5) subset E(H): True  |E(OR)|,|E(H)|= 200 250`. Note this gives $C_5\\vee C_5\\subseteq H_5^2(4)$, the OPPOSITE of the conclusion (6) the paper draws from it (see C33).",
   checks=["checks/C30_37_cayley.py"],
   passes={"restate": "E(C5∨C5) ⊆ E(H_5^2(4)).", "attack": "exhaustive",
           "proof_steps": "T⊆S ⇒ edge inclusion: OK", "hypothesis_ledger": "sum taken in ℕ (l. 270)",
           "cross_statement": "the next sentence ('Thus, we conclude', eq. (6)) reverses this inclusion"},
   prover_hint="prove", prover_note="decide, or T ⊆ S and monotonicity of fromRel.")

rv(claim_id="C33", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.95, severity="critical", category="Invalid inference",
   defect_location="eq. (6) (l. 254-256), concluded at l. 274 ('Thus, we conclude that')",
   exact_quote="H_{5}^{2}(4) \\subseteq C_{5} \\vee C_{5}.",
   evidence="The preceding sentence proves $E(C_5\\vee C_5)\\subseteq E(H_5^2(4))$, i.e. $C_5\\vee C_5\\subseteq H_5^2(4)$; (6) states the reverse inclusion, which is false. Witness: $g=(0,0),h=(2,2)$: $h-g=(2,2)$, $2+2\\ge4$ so adjacent in $H_5^2(4)$; neither coordinate of $\\pm(2,2)$ lies in $\\{1,4\\}$, so not adjacent in $C_5\\vee C_5$. Script: `C33 E(H) subset E(C5vC5)? False ... #such edges: 50`; `(0,0)-(2,2) in H: True  in C5vC5: False`. $|E(H)|=250>200=|E(C_5\\vee C_5)|$, so the inclusion fails under any reading of ⊆ on a common vertex set.",
   counterexample="(0,0)–(2,2): edge of H_5^2(4), not an edge of C5∨C5",
   checks=["checks/C30_37_cayley.py"],
   passes={"restate": "V equal and E(H_5^2(4)) ⊆ E(C5∨C5).", "attack": "edge counts 250 vs 200 already refute; explicit edge found",
           "proof_steps": "'Thus' from C32: WRONG (direction reversed)", "hypothesis_ledger": "none",
           "cross_statement": "C36 then applies Prop. 6 to (6); with the true inclusion C5∨C5 ⊆ H, Prop. 6 gives ξ(H) ≤ ξ(C5∨C5), the wrong direction for Claim 3"},
   prover_hint="refute", prover_note="witness (0,0),(2,2): decide that H.Adj holds and OR-adj fails.")

rv(claim_id="C34", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.95, severity="critical", category="Counterexample",
   defect_location="proof of R_quantum(g) = ½log₂5, l. 302",
   exact_quote="We have \\( C_{5}^{\\vee m} = \\overline{C_{5}^{\\boxtimes m}} = C_{5}^{\\boxtimes m} \\), and in particular \\( C_{5}^{\\vee 2} = C_{5}^{\\boxtimes 2} \\)",
   evidence="First equality holds up to isomorphism ($\\overline{G\\boxtimes H}=\\bar G\\vee\\bar H$ and $\\bar C_5\\cong C_5$). The second, $\\overline{C_5^{\\boxtimes m}}\\cong C_5^{\\boxtimes m}$, is false for every $m\\ge2$: $C_5^{\\boxtimes m}$ is $(3^m-1)$-regular, its complement is $(5^m-3^m)$-regular, and these differ for $m\\ge2$ (8 vs 16 at $m=2$). Self-complementarity of $C_5$ does not lift to strong powers. Script: `C34 |E(C5^v2)|= 200  |E(C5^x2)|= 100  isomorphic: False`; `complement(C5^x2) iso C5^x2: False`; m=3: 6125 vs 1625 edges.",
   counterexample="m=2: C5^{∨2} has 200 edges, C5^{⊠2} has 100",
   checks=["checks/C30_37_cayley.py"],
   passes={"restate": "∀m≥1, C5^{∨m} ≅ complement(C5^{⊠m}) ≅ C5^{⊠m}.", "attack": "degree count / networkx isomorphism at m=2,3",
           "proof_steps": "first '=' OK (up to iso); second '=' WRONG for m≥2",
           "hypothesis_ledger": "uses only self-complementarity of C5 (an m=1 fact)",
           "cross_statement": "contradicts the paper's own premise (l. 100, l. 224) that f and g have different m-instance graphs C5^{⊠m} ≠ C5^{∨m} and different rates"},
   alternate_readings=["Literal equality of labelled graphs: even the first '=' fails (the complement of C5 on Z5 is the step-2 cycle). Up to isomorphism: the second '=' fails for m≥2."],
   prover_hint="refute", prover_note="m=2: compare vertex degrees (16 vs 8) or edge counts by decide on Fin 5 × Fin 5.")

rv(claim_id="C35", outcome="PROOF_DEFECT", error_detected=True, confidence=0.85, severity="critical", category="Invalid inference",
   defect_location="eq. (2), l. 304-313, first equality and both case bounds",
   exact_quote="\\xi(C_{5}^{\\vee m}) = \\xi(C_{5}^{\\boxtimes m}) \\leq",
   evidence="(i) The equality $\\xi(C_5^{\\vee m})=\\xi(C_5^{\\boxtimes m})$ is derived from C34's false $C_5^{\\vee m}=C_5^{\\boxtimes m}$. (ii) The even case uses $\\xi(C_5^{\\boxtimes2})\\le5$, but Claim 3 bounds $\\xi(C_5^{\\vee2})$; the transfer again uses C34. (iii) The odd case uses Prop. 8 $\\xi\\le\\chi$, which is false in the paper's convention (non-adjacent ⇒ orthogonal): for the edgeless graph on 2 vertices $\\chi=1$, $\\xi=2$; the correct bound is $\\xi(G)\\le\\chi(\\bar G)$. Numerically the intermediate claim fails: in the paper convention $\\xi(C_5^{\\boxtimes2})$ equals the adjacent-orthogonal rank of $\\overline{C_5^{\\boxtimes2}}\\cong C_5\\vee C_5$; a 25-vertex optimisation (`checks/C35_xi_search*.py`) finds residual ≈0 for $C_5\\boxtimes C_5$ in $d=5$ (2e-9) but for $C_5\\vee C_5$ residual 7.11 (d=5, 90 restarts), 3.30 (d=6), 1.15 (d=7), 3e-7 (d=8). This suggests $\\xi(C_5^{\\boxtimes2})=8>3\\sqrt5$ while $\\xi(C_5^{\\vee2})=5$, so the first '=' and the bound $\\xi(C_5^{\\boxtimes2})\\le 3\\cdot5^{1/2}$ appear false at m=2 (numerical evidence, not a proof). The final bound $\\xi(C_5^{\\vee m})\\le3\\cdot5^{(m-1)/2}$ is nevertheless TRUE by a different route: $\\xi(C_5^{\\vee m})\\le\\chi(\\overline{C_5^{\\vee m}})=\\chi(\\bar C_5^{\\boxtimes m})=\\chi(C_5^{\\boxtimes m})\\le\\chi(C_5)^{m\\bmod2}\\chi(C_5^{\\boxtimes2})^{\\lfloor m/2\\rfloor}$ with $\\chi(C_5^{\\boxtimes 2})=5$.",
   checks=["checks/C35_xi_search.py", "checks/C35_xi_search2.py", "checks/C30_37_cayley.py"],
   passes={"restate": "ξ(C5^{∨m}) = ξ(C5^{⊠m}) ≤ {ξ(C5^{⊠2})^{m/2} | ξ(C5)χ(C5^{⊠2})^{(m-1)/2}} ≤ 3·5^{(m-1)/2}.",
           "attack": "m=2 numerics for ξ of both products",
           "proof_steps": "'=': WRONG (C34); even case ξ(C5^{⊠2})≤5: WRONG (transfers Claim 3 via C34); odd case: WRONG as justified (Prop. 8 false in the paper convention; Prop. 7 and χ(C5^{⊠2})=5 OK); final ≤ 3·5^{(m-1)/2}: OK as arithmetic",
           "hypothesis_ledger": "needs Prop. 7, Prop. 8, Claim 2, Claim 3; Prop. 8 fails for the convention of Def. 4",
           "cross_statement": "Claim 3 is about C5∨C5 but is used for C5⊠C5"},
   prover_hint="unclear",
   prover_note="final bound on ξ(C5^{∨m}) is provable via ξ(G) ≤ χ(Ḡ); the displayed middle terms are not; refuting the '=' at m=2 needs ξ(C5⊠C5) ≥ 6, hard in Lean.",
   new_claim_suggested="Prop. 8 (C19) in the paper's convention: ξ(G) ≤ χ(G) fails for edgeless graphs; the correct statement is ξ(G) ≤ χ(Ḡ).")

rv(claim_id="C36", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="critical", category="Misapplied result",
   defect_location="l. 292-294 with justification l. 232 ('the first inequality follows from (6) and Proposition 6')",
   exact_quote="\\xi(C_{5} \\vee C_{5}) \\leq \\xi(H_{5}^{2}(4)) \\leq \\xi_{sym}(H_{5}^{2}(4)) = 5",
   evidence="With ξ as in Def. 4 (non-adjacent ⇒ orthogonal), the first inequality is false. Upper bound: non-adjacent distinct pairs of $H_5^2(4)$ have difference in $\\{\\pm(2,0),\\pm(0,2)\\}$, so $\\overline{H_5^2(4)}$ is a $C_5\\square C_5$, which is 3-colourable; mapping colour classes to $e_1,e_2,e_3$ gives an orthogonal representation, so $\\xi(H_5^2(4))\\le3$. Lower bound: $\\alpha(C_5\\vee C_5)=4$ and an independent set needs orthonormal vectors, so $\\xi(C_5\\vee C_5)\\ge4$ (indeed $\\ge\\vartheta=5$). Hence $\\xi(C_5\\vee C_5)\\ge4>3\\ge\\xi(H_5^2(4))$. Script: `non-adjacency differences in H: [(0, 2), (0, 3), (2, 0), (3, 0)]`, `proper colouring of complement(H) with 3 colours: True -> xi_paper(H) <= 3`, `alpha(C5vC5)= 4`. Root cause: (6) is reversed (C33); the true inclusion $C_5\\vee C_5\\subseteq H$ plus Prop. 6 yields $\\xi(H)\\le\\xi(C_5\\vee C_5)$. The end conclusion, Claim 3 ($\\xi(C_5\\vee C_5)\\le5$), is still true in the paper convention ($\\le\\chi(\\overline{C_5\\vee C_5})=\\chi(C_5\\boxtimes C_5)=5$), so the chain is wrong but its target is not.",
   counterexample="ξ(H_5^2(4)) ≤ 3 < 4 ≤ ξ(C5∨C5) in the convention of Def. 4",
   checks=["checks/C30_37_cayley.py"],
   passes={"restate": "ξ(C5∨C5) ≤ ξ(H_5^2(4)) ≤ ξ_sym(H_5^2(4)) = 5.", "attack": "explicit 3-dim rep of H vs α-bound for C5∨C5",
           "proof_steps": "1st ≤: WRONG (relies on reversed (6)); 2nd ≤ (eq. 4): OK; '= 5': relies on C37, convention unverified",
           "hypothesis_ledger": "Prop. 6 needs G ⊆ H with G = H_5^2(4) and H = C5∨C5, which fails",
           "cross_statement": "l. 232 calls H_5^2(4) 'complement of a Cayley graph' while (5) defines it as a Cayley graph; Def. 7 is for complements of Cayley graphs"},
   alternate_readings=["Adjacent-orthogonal convention (footnote 3's other definition): ξ is then edge-monotone increasing and C32 directly gives the first ≤; but numerics (checks/C35_xi_search2.py) give the adjacent-orthogonal rank of C5∨C5 ≈ 8 > 5, so the chain would then fail at ξ(H) ≤ ξ_sym(H) = 5, i.e. the quoted [21] value would not apply to the paper's H. Under either convention the displayed chain breaks somewhere."],
   prover_hint="refute",
   prover_note="refute the first inequality: explicit 3-vector rep of H_5^2(4) via a 3-colouring of its complement, and 4 pairwise non-adjacent vertices of C5∨C5 ((0,0),(0,2),(2,0),(2,2)) forcing dim ≥ 4.")

rv(claim_id="C37", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.8, severity="minor", category="Misapplied result",
   defect_location="l. 246 (statement of Theorem 1 of [21] as quoted, read with Def. 6-8)",
   exact_quote="we have \\( \\xi_{sym}(H_{\\ell}^{n}(d)) = \\ell^{n - d/(\\ell-1)} \\)",
   evidence="Read with the paper's own Def. 6 (symmetrised Cayley adjacency), (5) and [k]={1,…,k} (as in l. 190), the quoted statement fails at the admissible endpoint $d=(\\ell-1)n$: for $\\ell=5,n=1,d=4$, $H_5^1(4)=\\mathrm{Cay}(\\mathbb Z_5,\\{4\\})=C_5$ (C30) and the formula gives $\\xi_{sym}=5^0=1$; but any orthogonal representation of $C_5$ needs dimension $\\ge2$ (it has both adjacent and non-adjacent distinct pairs, so this holds in either convention, and for the complement too since $\\bar C_5\\cong C_5$), and $\\xi_{sym}\\ge\\xi$ by (4). Same at $n=2,d=8$: $H_5^2(8)$ has 25 edges and a nonempty complement, and the formula gives 1. Script: `C37 H_5^1(4)==C5: True`, `H_5^2(8) edges: 25  complement nonempty: True`. So the graph/convention for which [21] proves the formula is not the paper's $H_\\ell^n(d)$ under Def. 4/6 (one reading that matches the boundary cases: orthogonality required iff both $g-h$ and $h-g\\in S$). The instance actually used ($\\ell=5,n=2,d=4$) is not directly refuted, but its applicability to the paper's H is unsupported, and in the paper convention $\\xi(H_5^2(4))\\le3$ (see C36).",
   counterexample="ℓ=5, n=1, d=4: H_5^1(4)=C5, formula gives ξ_sym = 1 < 2 ≤ ξ(C5)",
   checks=["checks/C30_37_cayley.py"],
   passes={"restate": "∀ℓ,n≥1, d∈[(ℓ-1)n], (ℓ-1)|d: ξ_sym(H_ℓ^n(d)) = ℓ^{n-d/(ℓ-1)}.", "attack": "boundary d=(ℓ-1)n",
           "proof_steps": "cited, no proof",
           "hypothesis_ledger": "which graph (H or its complement) and which convention is unclear (Def. 7 is for complements; (5) defines a Cayley graph)",
           "cross_statement": "conflicts with C30 at n=1"},
   alternate_readings=["If [k] meant {0,…,k-1}, d=(ℓ-1)n is excluded and the n=1 counterexample disappears; d=0 then gives K_ℓ (adjacent-orthogonal: ℓ, matches; paper convention on Cay: 1, fails; on the complement: ℓ, matches). The paper uses [k]={1..k} elsewhere.",
                       "The faithful statement of [21] may use a different graph; this is a misquotation or misapplication rather than an error in [21]."],
   prover_hint="refute",
   prover_note="as quoted with the paper's definitions: n=1, ℓ=5, d=4 gives H=C5, and dimension 1 cannot host an orthogonal pair; treat [21] as an axiom only after fixing its graph and convention.")

json.dump({"reviews": R}, open(os.path.join(AUD, "audit", "adversary_A5.json"), "w", encoding="utf8"),
          ensure_ascii=False, indent=1)
print("ok", len(R))
