import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(base, '..', 'paper.md'), encoding='utf8').read()
R = []
R.append(dict(claim_id="C24", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.92, severity="minor",
 category="Counterexample", defect_location="Theorem 3.1 (l. 126); also the abstract (l. 9)",
 exact_quote="Theorem 3.1. A non-trivial Polish group cannot be uniquely homogeneous.",
 evidence=("The two-element group $\\mathbb Z/2$ with the discrete topology is a Polish group with more than one element (non-trivial). "
  "Every bijection of a discrete space is a homeomorphism, so $\\mathrm{Homeo}(\\mathbb Z/2)=\\{\\mathrm{id},\\text{swap}\\}$: for $p=q$ only id carries $p$ to $q$, for $p\\neq q$ only the swap does. "
  "Hence $\\mathbb Z/2$ is uniquely homogeneous (definition l. 114), contradicting Theorem 3.1. The intended derivation (uniquely homogeneous $\\Rightarrow$ every topological automorphism is id (C25), contradicting Theorem 1.1) only works for $|G|>2$, the hypothesis of Theorem 1.1 (l. 11); Theorem 3.1 never states $|G|>2$, and 'non-trivial group' standardly means $|G|>1$. "
  "Script output (checks/C24_two_element_group.py): `1 uniquely homogeneous: True`, `2 uniquely homogeneous: True`, `3/4/5: False`; `Aut(Z/2) = [(0, 1)]` (only the identity). "
  "The abstract's 'there are no uniquely homogeneous Polish groups' (l. 9) additionally fails for the trivial group. Repair: assume more than two elements."),
 missing_hypothesis="|G| > 2 (more than two elements), as in Theorem 1.1",
 stated_elsewhere="Only in Theorem 1.1 (l. 11), not in Theorem 3.1",
 counterexample="G = Z/2 with the discrete topology: Homeo(G) = {id, swap}, so exactly one homeomorphism carries p to q for every p, q.",
 checks=["checks/C24_two_element_group.py"],
 passes=dict(restate="For every Polish group G with |G|>1, not (forall p q, exists! homeomorphism h with h p = q).",
  attack="Finite discrete groups: n=2 is uniquely homogeneous (one bijection per pair), n>=3 not. Z/2 refutes the claim.",
  proof_steps="No written proof. Implicit route: (a) uniquely homogeneous => only id is a topological automorphism (C25): OK; (b) contradicts Thm 1.1: WRONG for |G|=2, since Thm 1.1 needs |G|>2.",
  hypothesis_ledger="'non-trivial' (|G|>1) is weaker than Thm 1.1's |G|>2; the gap is exactly the group of order 2.",
  cross_statement="Inconsistent with Thm 1.1's own hypothesis; Barit-Renaud is likewise stated for >2 elements (l. 3). Abstract l. 9 overstates further (trivial group)."),
 alternate_readings=["If 'non-trivial' meant 'more than two elements' the theorem follows from C25 + Theorem 1.1; this reading is non-standard and not stated in the paper."],
 prover_hint="refute",
 prover_note="Witness: Multiplicative (ZMod 2) with discrete topology; every Equiv is a homeomorphism and Equiv.Perm (Fin 2) has 2 elements, one per (p,q).",
 new_claim_suggested=None))
R.append(dict(claim_id="C25", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.9, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("If a topological group $G$ is uniquely homogeneous, inversion $g\\mapsto g^{-1}$ and any topological automorphism are homeomorphisms fixing $e$, as is id. Uniqueness at $p=q=e$ forces both to equal id: $g^{-1}=g$ for all $g$ (Boolean, hence abelian) and every topological automorphism is the identity. "
  "The space-level part (uniquely homogeneous LC Polish $X$ is homeomorphic to Homeo(X)) follows from Effros: the orbit map $h\\mapsto h(p)$ is a continuous open bijection since stabilisers are trivial; cited as [10, Thms 3.15, 3.16]."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="Topological group G with forall p q, exists! homeo h, h p = q  =>  (forall g, g*g = 1) and (forall phi : G ≃ₜ* G, phi = id).",
  attack="Z/2 and the trivial group satisfy it (only id automorphism, Boolean). The argument is two lines; no counterexample possible.",
  proof_steps="inversion fixes e: OK; automorphism fixes e: OK; uniqueness at p=q=e: OK.",
  hypothesis_ledger="Only unique homogeneity at the pair (e,e) is used; no Polish/LC hypotheses needed.",
  cross_statement="Consistent with C24's intended route; it is the |G|=2 gap of Thm 1.1, not C25, that breaks C24."),
 alternate_readings=[], prover_hint="prove",
 prover_note="Apply the ∃! at p=q=1 to Homeomorph.inv vs Homeomorph.refl, and to phi.toHomeomorph vs Homeomorph.refl.",
 new_claim_suggested=None))
R.append(dict(claim_id="C26", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.93, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="A Hausdorff locally compact second-countable space is regular and second countable, hence metrizable (Urysohn); a locally compact Hausdorff space is open in its one-point compactification (compact metrizable here), hence completely metrizable; separable by second countability. So the group topology is Polish. Standard fact; the group structure is not needed.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="[Group G][TopologicalSpace G][IsTopologicalGroup G][T2Space G][LocallyCompactSpace G][SecondCountableTopology G] => PolishSpace G.",
  attack="Uncountable discrete groups fail second countability (excluded); R, Z, compact Lie groups fine.",
  proof_steps="Standard citation-level fact: OK.",
  hypothesis_ledger="Hausdorff for metrizability; second countability for separability; LC for completeness.",
  cross_statement="No conflict."),
 alternate_readings=[], prover_hint="prove",
 prover_note="Mathlib should provide PolishSpace from LocallyCompactSpace + T2Space + SecondCountableTopology (metrizable + open in one-point compactification).",
 new_claim_suggested=None))
R.append(dict(claim_id="C27", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence="Van Mill's group (l. 3) is Baire, separable metrizable, connected (hence infinite, so >2 elements) and its only homeomorphisms are translations. A topological automorphism fixes $e$ and a translation fixing $e$ is the identity, so the only topological automorphism is id. Hence Theorem 1.1 fails without complete metrizability, as stated. Rests on [11]; the inference from [11] to the remark is valid.",
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="There is a Baire separable metrizable group with >2 elements whose only topological automorphism is the identity.",
  attack="Need >2 elements: a connected non-trivial group is infinite. OK.",
  proof_steps="translation fixing e = id: OK; [11] taken as given.",
  hypothesis_ledger="Depends only on the cited properties of van Mill's example.",
  cross_statement="Consistent with the l. 3 description of [11]; van Mill's group is uniquely homogeneous, hence Boolean, consistent with C25."),
 alternate_readings=[], prover_hint="unclear",
 prover_note="Citation-dependent; only 'homeomorphisms are translations => topological automorphisms trivial' is formalisable (easy).",
 new_claim_suggested=None))
R.append(dict(claim_id="C28", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.75, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("Sketch of Ungar's argument. Effros [6, Thm 2.1]: for a Polish group acting continuously and transitively on a Polish space $X$, the orbit map $G\\to X$ is open, so $X\\cong G/G_x$. Arens: for locally compact $X$ the g-topology (footnote, l. 134-138) makes Homeo(X) a topological group acting continuously; for LC Polish $X$ it is Polish. If $X$ is uniquely homogeneous the stabiliser is trivial and $h\\mapsto h(p)$ is a homeomorphism Homeo(X) → X. Each step is a correct reading of the cited results. "
  "Ambiguity: l. 116 'X is a quotient of G if X is homogeneous' must mean homogeneous under the action of G (transitive); under the purely topological reading it is false (trivial group acting on a homogeneous X), but the application uses G = Homeo(X), where the two coincide, so not a finding. "
  "Side note for the orchestrator: l. 122 'fully answered Burguess' question in the negative for general locally compact Polish spaces' would be false if read as 'no uniquely homogeneous LC Polish space exists' (the one- and two-point discrete spaces are uniquely homogeneous), but Burgess' question concerns continua, where it is fine; this is the same |G|<=2 issue as C24."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="(i) Polish G acting continuously and transitively on Polish X => X ≅ G/G_x; (ii) Homeo(X) with g-topology is Polish with continuous action for LC Polish X; (iii) uniquely homogeneous LC Polish X ≅ Homeo(X), a Boolean LC Polish group with only trivial topological automorphisms.",
  attack="One- and two-point spaces are consistent with (iii) (Homeo trivial or Z/2). Only the topological reading of 'homogeneous' in (i) fails.",
  proof_steps="Effros citation OK (transitive reading); Arens citation OK; trivial stabiliser => continuous open bijective orbit map OK; Boolean / no automorphisms via C25 OK.",
  hypothesis_ledger="Local compactness used for Arens; Polishness for Effros.",
  cross_statement="Consistent with C25. The l. 122 over-claim shares the two-element gap of C24."),
 alternate_readings=["'homogeneous' = G acts transitively (correct)", "'homogeneous' = topologically homogeneous (false in general, not the sense used)"],
 prover_hint="unclear",
 prover_note="Effros' theorem and the Arens g-topology are not in Mathlib; only the C25 group-theoretic core is formalisable.",
 new_claim_suggested=None))
for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper, r["claim_id"]
json.dump({"reviews": R}, open(os.path.join(base, "audit", "adversary_D.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print("ok")
