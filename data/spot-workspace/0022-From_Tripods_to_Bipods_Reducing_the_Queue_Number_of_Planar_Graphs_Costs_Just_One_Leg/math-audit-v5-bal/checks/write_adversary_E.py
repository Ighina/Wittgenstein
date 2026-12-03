import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = []
R.append({"claim_id": "C27", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.7, "severity": None, "category": None,
"defect_location": None, "exact_quote": None,
"evidence": "Counts verified (checks/C31_count.py): $2+3\\cdot2\\cdot6=38$, $|L\\cup Q_b^\\ell|=2\\cdot6+1=13$, Lemma 4.8 gives $39$, and $38-13=25$ matches Theorem 1.7. The intra-bag part (Claims 4.10, 4.11) was verified sound. The inter-bag part uses $3\\ell\\,qn(H)=36$ queues, exactly the DJMMUW count. The paper's explicit split into $X^s_h,X^\\ell_h$ is in a lost image, and the written proof of Claim 4.12 has an invalid step (see C30). The conclusion survives: for a fixed type and H-queue, a rainbow of 3 edges forces 3 distinct vertices of one bag in one layer (checks/C30_letter_rules.py: max rainbow 2), so 2 queues suffice by Heath-Rosenberg. L-type queues stay intra-layer, so the 13-queue subset also survives.",
"missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
"checks": ["checks/C31_count.py", "checks/C28_bag_onequeue.py", "checks/C30_letter_rules.py"],
"passes": {"restate": "Every planar G has qn<=38. For triangulated embedded G with BFS layering rooted on the outer face, there is a 38-queue layout with 13 queues holding only intra-layer edges.",
"attack": "Counts and the comparison with Lemma 4.8 (39) and Theorem 1.7 (25) are consistent. No counterexample is possible against a DJMMUW-type bound.",
"proof_steps": "Thm 3.4 gives H-partition, width 2, acyclic bipods: cited. Thm 1.4 gives qn(H)<=6: cited. Claim 4.10: OK. Claim 4.11: OK. Claim 4.12: GAP/WRONG step (mixed cases x=x',y!=y' and x!=x',y=y'), fillable by the rainbow argument. Count: OK.",
"hypothesis_ledger": "Triangulated and root on the outer face are needed for Thm 3.4. Planar G is reduced by augmentation; qn is monotone under subgraphs.",
"cross_statement": "The global order of l.401 restricted to a bag equals <_x (both layer-major), so Claim 4.10 transfers. Queue names B (l.421) vs R (l.428) are inconsistent but harmless."},
"alternate_readings": [], "prover_hint": "unclear", "prover_note": "Planarity is not formalisable here. Informally it holds via DJMMUW Lemma 8 with l=2 plus the 2-queue intra-bag argument.", "new_claim_suggested": None})
R.append({"claim_id": "C28", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.88, "severity": None, "category": None,
"defect_location": None, "exact_quote": None,
"evidence": "Brute force (checks/C28_bag_onequeue.py): two vertical paths at all start/end layers 0..6 plus one cross edge anywhere with layer difference <=1 (covers a root at the shallow end and at the deep end), with order $u_i\\mapsto 2i$, $v_i\\mapsto 2i+1$. Output: `configurations tested 3108 nestings found 0`. Reason: a path edge spans 2 positions and a cross edge spans at most 3, so only a span-3 cross edge $(u_i,v_{i+1})$ could contain an edge, and that edge would be $(v_i,u_{i+1})$, a second cross edge, which an acyclic bipod lacks.",
"missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/C28_bag_onequeue.py"],
"passes": {"restate": "For an acyclic bipod B_x, ordered layer-major with u_i before v_i, no two induced edges nest.",
"attack": "Exhaustive check on small instances found no nesting.",
"proof_steps": "Same-path case: OK. Root-edge case (l.403): text garbled, and '(u_sigma, v_sigma+1)' is not an edge of an acyclic bipod, but the conclusion holds. Cross-path case (l.405): the 'i = 2' subcase lists two edges on the same path P2, which contradicts i != j (garbled), but the conclusion holds. Proof text is corrupted: GAP only.",
"hypothesis_ledger": "Acyclicity (a single cross edge) is used. Without it, $(u_i,v_{i+1})$ and $(v_i,u_{i+1})$ would nest.",
"cross_statement": "Definition of <_x (l.393): 'alpha_i <_x beta_j with s_x <= i <= j', read literally with i=j, gives v_i <_x u_i, which contradicts u_i <_x v_i. This is a typo for i<j."},
"alternate_readings": ["The literal i<=j rule is not an order. Under the charitable reading i<j the claim holds."],
"prover_hint": "prove", "prover_note": "Position keys 2i / 2i+1. Path edges have span 2, the cross edge has span <=3, so the only possible nesting needs a second cross edge.", "new_claim_suggested": None})
R.append({"claim_id": "C29", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.8, "severity": None, "category": None,
"defect_location": None, "exact_quote": None,
"evidence": "Q_b^i holds the intra-bag inter-layer edges. Q_b^l holds the intra-bag intra-layer edges, which means only the root edge when sigma=s, so at most one per bag. Different bags in the same layer: the bags are contiguous blocks ordered by $\\prec_H$, so the upper endpoints follow the same bag order, which gives $v\\prec v'$. Different layers: $v$ lies in an earlier layer than $v'$. The same bag is covered by Claim 4.10, because the global order restricted to a bag is $\\prec_x$. Splitting into two queues is necessary: a span-1 inter-layer edge of bag x can nest over an intra-layer root edge of a later bag y in the same layer.",
"missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
"passes": {"restate": "Statement lost. Read as: Q_b^i and Q_b^l each contain no nesting pair.", "attack": "A mixed queue nests (an inter-layer edge in bag x over the intra-layer root of bag y), which explains why there are two queues. Within each queue, no nesting.",
"proof_steps": "Different bags in the same layer: OK. Different layers: OK.", "hypothesis_ledger": "Uses: an acyclic bipod has at most one intra-layer edge, and the global order is layer-major.", "cross_statement": "Consistent with Claim 4.10 and the order on l.401."},
"alternate_readings": [], "prover_hint": "prove", "prover_note": "Lex order (layer, bag rank, path index). Show the upper endpoints are monotone in the lower endpoints.", "new_claim_suggested": None})
R.append({"claim_id": "C30", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.72, "severity": "minor", "category": "Invalid inference",
"defect_location": "proof of Claim 4.12, last two cases (l. 426)",
"exact_quote": "If x = x′ but y ≠ y′, we necessarily have u = u′ = u^x_{i+k}",
"evidence": "Take $u\\in B_x$, $u'\\in B_{x'}$, $v\\in B_y$, $v'\\in B_{y'}$. The case $x=x'$, $y\\ne y'$ is dismissed by asserting $u=u'$. That does not follow. $B_x\\cap L_i$ can hold two vertices $u^x_i\\prec v^x_i$, and H-edges $(x,y),(x,y')$ that share $x$ may sit in the same H-queue $H_h$. With $y'\\prec_H y$, the edges $(u^x_i,\\cdot^y)$ and $(v^x_i,\\cdot^{y'})$ nest. The symmetric case $x\\ne x'$, $y=y'$ is dismissed with 'v = v′', which is equally unjustified: $(\\cdot^x,v^y)$ nests $(\\cdot^{x'},u^y)$ for $x\\prec_H x'$. The only case the proof actually handles is $x=x'$, $y=y'$ (l.425), and that case suggests the s/l split depends on the endpoint letters. checks/C30_letter_rules.py shows that none of the 16 letter-only rules works, for each of the types L, F, B: `L letter-only rules avoiding all nestings: 0 of 16` (same for F and B). Example: with l = {(u^x,v^y)} we get `case2 x=x2,y2<y nesting same-queue pair: ('x','u','y','u') ('x','v','y2','u')`. Max rainbow is 2 in every configuration, so a valid 2-queue split exists (Heath-Rosenberg / DJMMUW rainbow argument). The claim is therefore repairable, but the written argument does not establish it, and the actual assignment rule is in a lost image. Also on l.423, 'v in L_i and v' in L_j' is only right for type L; for F/B the right endpoints are in L_{i+-1}, L_{j+-1}, and the conclusion still holds.",
"missing_hypothesis": None, "stated_elsewhere": None,
"counterexample": "Abstract instance: x <_H y' <_H y with (x,y),(x,y') in one H-queue. Same-layer (L-type) edges (u^x_i,u^y_i) and (v^x_i,u^{y'}_i) nest in the order of l.401, and the proof's case analysis does not cover them. Realisability in a planar G through the paper's construction was not built.",
"checks": ["checks/C30_letter_rules.py"],
"passes": {"restate": "For each type X in {L,F,R(B)}, alpha in {s,l}, h<=6, the inter-bag edges assigned to X^alpha_h are pairwise non-nesting under the order of l.401.",
"attack": "The assignment rule is lost, so the statement cannot be broken directly. Letter-only rules all fail (script). A non-letter 2-split exists (max rainbow 2).",
"proof_steps": "Different layers: OK (the 'v in L_i' slip is harmless). y=x', y'=x: OK. x!=x', y!=y': OK, reduced to non-nesting in H_h. x=x', y=y': OK if s/l separate the two crossing letter pairs. x=x', y!=y': WRONG ('u=u'' is unjustified). x!=x', y=y': WRONG ('v=v'' is unjustified). Also typos: '(x, y), (y, y')' for (x',y'), and 'B = L' for X = B/R.",
"hypothesis_ledger": "Uses: H_h is non-nesting, at most 2 vertices per bag per layer, layer-major order. The mixed cases would need an assignment rule that the text never gives.",
"cross_statement": "Queue name B (l.421, 425) vs R (l.428). The type is defined by the layer offset k of the <_H-later bag (l.425)."},
"alternate_readings": ["If the lost rule is non-local (e.g. chosen by rainbow depth), the claim can be true, but the proof's mixed-case argument is still invalid."],
"prover_hint": "unclear", "prover_note": "The statement depends on the lost assignment rule. Prove the rainbow<=2 lemma instead (3 nested edges force 3 vertices of one bag-layer).",
"new_claim_suggested": "Lemma: within a fixed type and H-queue, no 3 inter-bag edges are pairwise nested (rainbow <= layered width 2), hence they split into 2 queues."})
R.append({"claim_id": "C31", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.9, "severity": None, "category": None, "defect_location": None, "exact_quote": None,
"evidence": "checks/C31_count.py: `total 38`, `intra-layer |L u Q_b^l| = 13`, `Lemma 4.8 bound ... = 39`, `38-13 = 25`. The L-type queues hold only intra-layer inter-bag edges (k=0), and Q_b^l holds only intra-layer intra-bag edges.",
"missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/C31_count.py"],
"passes": {"restate": "2 + 6*3*2 = 38 queues. L^s_h, L^l_h (12) plus Q_b^l make 13 intra-layer queues.", "attack": "Arithmetic is exact.", "proof_steps": "OK", "hypothesis_ledger": "none", "cross_statement": "Consistent with l.383 (39) and Theorem 1.7 (25)."},
"alternate_readings": ["'L' on l.428 denotes the set {L^s_h, L^l_h}, not the layering L. That is a notation clash only."],
"prover_hint": "prove", "prover_note": "norm_num: 2+6*3*2=38 and 2*6+1=13.", "new_claim_suggested": None})
R.append({"claim_id": "C32", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.75, "severity": None, "category": None, "defect_location": None, "exact_quote": None,
"evidence": "This is Theorem 4.9's first sentence. A planar G is augmented to a triangulated plane graph, and qn is monotone under subgraphs. The bound matches the inter-bag count of DJMMUW Lemma 8 (36), with an intra-bag improvement 3->2 that was verified in Claims 4.10/4.11. The only proof defect is in Claim 4.12 (C30), and it is repairable by the rainbow argument.",
"missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": ["checks/C31_count.py"],
"passes": {"restate": "Every planar graph has queue number <= 38.", "attack": "Consistent with the known bounds (DJMMUW 49 and later improvements). No conflict.", "proof_steps": "Reduction to Theorem 4.9: OK.", "hypothesis_ledger": "none", "cross_statement": "Identical to Theorem 4.9's first sentence."},
"alternate_readings": [], "prover_hint": "unclear", "prover_note": "Not formalisable (planarity). It is informally sound given Theorems 3.4 and 1.4.", "new_claim_suggested": None})
json.dump({"reviews": R}, open('audit/adversary_E.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
s = open('../paper.md', encoding='utf-8').read()
for r in R:
    if r['exact_quote']:
        assert r['exact_quote'] in s, r['claim_id']
print('ok')
