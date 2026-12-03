import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf-8').read()
q21 = "we have v_i(f) ≺_C v_i(f') for i ∈ {1, ..., 4} and v_i(f), v_i(f') ≠ ∅"
q21b = ("Otherwise, v_1(f) = v_1(f') and (v_1(f), v_i(f)) and (v_1(f'), v_i(f')) occur in the same "
        "left-to-right order around v_1(f) as f and f'. Thus, the claim follows.")
for q in (q21, q21b):
    assert q in paper, q
R = []


def rv(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, checks=[], alternate_readings=[],
                new_claim_suggested=None)
    base.update(k)
    R.append(base)


rv(claim_id="C17", confidence=0.7, checks=["checks/C17_placement.py"],
   evidence=("Statement lost (image). Proof audited case by case: spans of all new edges are 1 or 2 in all four "
             "cases; vertices of each new face lie on consecutive distinct layers; new upper envelope x-monotone; "
             "lower envelope unchanged. Two GAPs, both fillable: (i) 'Hence, assume that n_f > 2' should read "
             "$n_f \\ge 2$ (n_f = 2 literally uncovered; typo). (ii) In cases 2 and 4 the middle vertex is placed at "
             "layer $\\ell(u)+1$ with 'x between x(u) and x(v)'; necessary but not sufficient to lie above the span-2 "
             "edge e_f. Script: t1=(0,0), t3=(1,2): x(t2)=0.5 or 0.75 gives `above e_f: False`, x(t2)=0.25 gives True. "
             "Choosing x close to x(u) always works since the region above an x-monotone envelope is empty, so a gap, "
             "not an error. Biconnectivity augmentation of an outerplane graph (triangles at cut vertices in the outer "
             "face) keeps internal faces triangles/quads."),
   passes={"restate": "Outerplane graph with internal faces C3/C4 has a straight-line layered drawing: spans 1 or 2 (P1), each internal face on distinct consecutive layers, x-monotone upper envelope, one-edge lower envelope.",
           "attack": "Span of every new edge in the four cases; placement in cases 2/4 numerically (insufficient as worded, fixable).",
           "proof_steps": "base OK; 'n_f > 2' GAP (typo for >=2); leaf order of weak dual OK; e_f on upper envelope OK; case1 OK; case2 GAP (x placement); case3 OK; case4 GAP (x placement); invariants OK",
           "hypothesis_ledger": "biconnectivity used for leaf-face attachment; C3/C4 faces used for the four cases.",
           "cross_statement": "P1 consumed by C20 (all edges assigned); P2/P3 consumed by v_i(f) definition and C21."},
   prover_hint="unclear", prover_note="Drawing statement lost; informal only. Repair: put middle vertex near x(u).")

rv(claim_id="C18", confidence=0.65,
   evidence=("No concrete failure found; proof is sketchy. Checked: (a) an L_i vertex cannot lie strictly inside a "
             "cycle of L_i vertices (it would not be on the outer face after deleting L_0..L_{i-1}), so internal faces "
             "of a component of G_i contain no L_i or L_{i-1} vertex and no chord; (b) binding edges join consecutive "
             "levels (deleting an outer vertex u puts its neighbours on the outer face). 'Internal faces of G_i are "
             "triangles/quads' rests on invariant I4.2.1 (each such face was a face at some construction stage), "
             "asserted rather than argued, since faces of G_i are unions of final faces of G. Hand constructions with "
             "CR1/CR2 (minimal attachments) produced no longer face. GAP, not a finding."),
   passes={"restate": "Each component of G_i is outerplane with internal faces C3/C4 and for i>0 lies inside a face of G_{i-1}.",
           "attack": "Mixed-level faces, CR1 with two attachments, CR2 with opposite attachments to build a longer L_i face: none found.",
           "proof_steps": "base G_0 OK; 'C inside a face of G_{i-1}' OK; I4.2.1 maintenance GAP; Claim 4.3 OK (see C19); final 'follows immediately' GAP (faces of G_i vs faces of G)",
           "hypothesis_ledger": "canonical embedding used to place inserted vertices inside faces.",
           "cross_statement": "Used by C22; the 'exactly one component' consequence holds by enclosure."},
   prover_hint="unclear", prover_note="Plane-embedding argument; key lemma: no L_i vertex strictly inside an L_i cycle.")

rv(claim_id="C19", confidence=0.75,
   evidence=("Induction checked. An L_i vertex inserted into a face whose boundary is all L_i (a cycle at that stage) "
             "would be enclosed by an L_i cycle, hence not in L_i; so it is inserted into a face containing an L_{i-1} "
             "vertex, as claimed. The proof ignores interleaving with insertions of L_{i+1} vertices, but any vertex "
             "sharing a face with an L_{i-1} vertex x has level <= i (removing outer vertex x merges its faces with the "
             "outer face), so L_{i+1} vertices only enter faces with no L_{i-1} vertex and the claim survives. GAP."),
   passes={"restate": "Faces created by inserting L_i vertices into a face f of G_{i-1} contain only L_i and L_{i-1} vertices.",
           "attack": "Interleaved L_{i+1} insertions; CR1 without t3 giving a quad with an L_{i-1} vertex (new vertex then is L_i).",
           "proof_steps": "base n_i=1 OK; 'must be visible from L_{i-1}' OK (enclosure); interleaving GAP",
           "hypothesis_ledger": "CR1/CR2 keep faces C3/C4.",
           "cross_statement": "Consistent with l.307 (binding edges differ by one level)."},
   prover_hint="unclear", prover_note="Enclosure argument on the plane embedding.")

rv(claim_id="C20", confidence=0.9, checks=["checks/C20_samespan_nonest.py"],
   evidence=("Both cases verified. If $\\ell(u)<\\ell(u')$: u before u' and $\\ell(v)<\\ell(v')$ so v before v'; no "
             "nesting in either orientation. If $\\ell(u)=\\ell(u')$: u left of u' and v' left of v on the same two "
             "horizontal lines forces two straight segments to cross unless they share an endpoint, and shared "
             "endpoints never nest (nesting is strict). Random test: `pairs tested 499731 nesting non-crossing pairs 0` "
             "(random straight-line layered drawings, spans 1 and 2, order = layer then x)."),
   passes={"restate": "Planar straight-line layered drawing, order by (layer, x): two edges of equal span (1 or 2) never nest.",
           "attack": "Shared endpoints; span-2 edges through a middle layer; random drawings.",
           "proof_steps": "different lower layers OK; same lower layer OK (crossing); shared endpoint not discussed, harmless",
           "hypothesis_ledger": "planarity + straight lines used in case 2; P1 used for completeness of assignment.",
           "cross_statement": "Relies on Lemma 4.1 P1; consistent."},
   prover_hint="prove", prover_note="Planarity as order preservation for edges between the same two layers; two-case order argument.")

rv(claim_id="C21", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.6, severity="minor",
   category="Counterexample",
   defect_location="Claim 4.5 statement (l. 359) and last sentence of its proof (l. 363)", exact_quote=q21,
   counterexample=("Base triangle g=(t1,t2,t3) at (0,0),(0.2,1),(1,2), lower envelope e_o=(t1,t3); attach triangle f "
                   "on upper-envelope edge (t1,t2) by Case 1 of Lemma 4.1 with new vertex s3=(0.1,2). Then "
                   "v_1(f)=v_1(g)=t1 and v_2(f)=v_2(g)=t2, so neither order of f,g makes v_1 and v_2 strictly ordered."),
   checks=["checks/C21_strict_order.py"],
   evidence=("Script: `crossings: []`, `v_1(g)=t1 v_1(f)=t1 strictly ordered either way: False`, "
             "`v_2(g)=t2 v_2(f)=t2 strictly ordered either way: False`. The drawing is exactly one Lemma 4.1 produces. "
             "The claim as written (strict $\\prec_C$ for every i where both are defined) fails for any two faces "
             "sharing an edge $(v_1,v_2)$, which is common. The proof's last step ('Otherwise, v_1(f) = v_1(f') ... "
             "same left-to-right order ... Thus, the claim follows.') asserts strictness where the two edges coincide. "
             "The non-strict version $v_i(f) \\preceq_C v_i(f')$ follows by the same argument (disjoint wedges at a "
             "common v_1; non-crossing y-monotone curves otherwise) and is all Claim 4.7 uses (u ≺ u' with f' first "
             "would give v_k(f') ⪯ v_k(f), contradiction). Severity minor: Theorem 1.4 survives. Literal-reading "
             "defect, hence moderate confidence."),
   alternate_readings=["strict ≺_C (literal): false, counterexample above",
                       "non-strict ⪯_C (likely intended): sound, and sufficient for Claim 4.7"],
   passes={"restate": "There is a total order on the internal faces of C with f before f' implying v_i(f) ≺_C v_i(f') for all i in 1..4 with both defined.",
           "attack": "Adjacent faces sharing an edge at their lowest vertex: strictness fails.",
           "proof_steps": "order definition OK; different layers OK; same layer distinct v_1 OK for ⪯ (strict fails if v_i shared); same v_1 WRONG for strict when edges coincide",
           "hypothesis_ledger": "P2/P3 of Lemma 4.1 (consecutive layers) used for layer arithmetic.",
           "cross_statement": "Claim 4.7 uses only the contrapositive, which survives with ⪯."},
   prover_hint="refute", prover_note="Strict version refuted by two triangles sharing edge (v1,v2); prove the ⪯ version instead.")

rv(claim_id="C22", confidence=0.75,
   evidence=("A component D of G_{i+1} lies inside an internal face of one component C of G_i (another component of "
             "G_i cannot sit inside an internal face of C, since it would not be on the outer face after deleting "
             "L_0..L_{i-1}), so by planarity D is adjacent only to vertices of that face. Components of G_{i+1} are "
             "appended in component order, so C before C' gives u ≺ u' and v ≺ v'. Cosmetic: 'By Invariant I1.4.3, we "
             "also have u ≺ u'' should cite the component-order invariant I1.4.2 (invariants are in images)."),
   passes={"restate": "Binding edges between L_i and L_{i+1} from different components of G_i do not nest.",
           "attack": "A component of G_{i+1} adjacent to two components of G_i: impossible by enclosure.",
           "proof_steps": "u ≺ u' OK (I1.4.2); 'exactly one component' OK from Lemma 4.2 + enclosure; v ≺ v' OK",
           "hypothesis_ledger": "Lemma 4.2 (inside a face), insertion order.",
           "cross_statement": "Invariant cited as I1.4.3 where I1.4.2 is meant."},
   prover_hint="unclear", prover_note="Block structure of the order; informal.")

rv(claim_id="C23", confidence=0.72,
   evidence=("Read with the evident assignment 'binding edges from v_k(f) into the components inside f go to B_k' "
             "(the text writes v_i(f) with B_k; literally 'all binding edges incident to' would give a vertex that is "
             "v_2(g) and v_1(f) two queues). Cases: u=u' (whether or not f=f'): shared endpoint, no nesting; the proof "
             "only mentions f=f' but u=u' with f≠f' is trivially fine. u ≺ u': if f' were first, Claim 4.5 (even in its "
             "⪯ form) gives v_k(f') ⪯ v_k(f), contradiction; so f first, its components are appended first, v ≺ v'. "
             "Every binding edge gets a queue since its L_i endpoint lies on the face containing its L_{i+1} "
             "component. Not affected by the C21 strictness defect."),
   alternate_readings=["literal 'all binding edges incident to v_i(f)': conflicting queue assignments; not intended"],
   passes={"restate": "Two binding edges from the same component C of G_i in the same queue B_k do not nest.",
           "attack": "u = v_k(f) = v_k(f') for distinct faces; u = v_1(f) = v_2(g).",
           "proof_steps": "u=v_k(f), u'=v_k(f') OK; f=f' => u=u' OK; u≠u' => f first OK (contrapositive of 4.5); v ≺ v' OK",
           "hypothesis_ledger": "Claim 4.5, Lemma 4.2, face-order insertion.",
           "cross_statement": "Robust to the C21 strictness defect."},
   prover_hint="unclear", prover_note="Contrapositive of the ⪯ version of Claim 4.5 plus block order.")

rv(claim_id="C24", confidence=0.7,
   evidence=("Checked interactions not covered by the sub-claims: level edges of different components lie in disjoint "
             "contiguous blocks of ≺ and cannot nest; all L_i vertices precede all L_{i+1} vertices, so B_k edges "
             "between L_i/L_{i+1} and L_{i+1}/L_{i+2} cannot nest; every binding edge gets some B_k. Six queues "
             "L1, L2, B1..B4. Remaining issues are the sub-claims' (C21 strictness, minor; C17 placement and C18 "
             "invariant gaps) and the invariants/base cases hidden in images. Consistent with Alam et al. (5 queues for "
             "planar 3-trees, a subclass) and Wiechert (15 for treewidth 4)."),
   passes={"restate": "Every planar quasi-4-tree has queue number at most 6.",
           "attack": "Cross-level and cross-component nestings inside L1, L2, B_k.",
           "proof_steps": "C20 OK; C22 OK; C23 OK; cross-level OK; assignment completeness OK",
           "hypothesis_ledger": "canonical embedding; Lemma 4.1 P1-P3; Lemma 4.2.",
           "cross_statement": "Invariant numbering inconsistent (I1.4.3 cited for component order)."},
   prover_hint="unclear", prover_note="Not formalisable here; sound modulo the non-strict fix of C21.")

json.dump({"reviews": R}, open(os.path.join(AUD, 'audit', 'adversary_D.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", len(R))
