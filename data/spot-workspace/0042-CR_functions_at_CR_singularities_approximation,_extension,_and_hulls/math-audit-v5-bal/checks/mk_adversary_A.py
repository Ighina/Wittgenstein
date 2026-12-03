import json, sys
paper = open(sys.argv[1], encoding='utf-8').read()
R = []


def rev(cid, outcome, err, conf, prover, pnote, restate, attack, steps, ledger, cross, evidence,
        sev=None, cat=None, loc=None, quote=None, checks=None, alts=None, newc=None, missing=None):
    if quote:
        assert quote in paper, (cid, quote)
    R.append({"claim_id": cid, "outcome": outcome, "error_detected": err, "confidence": conf,
              "severity": sev, "category": cat, "defect_location": loc, "exact_quote": quote,
              "evidence": evidence, "missing_hypothesis": missing, "stated_elsewhere": None,
              "counterexample": None, "checks": checks or [],
              "passes": {"restate": restate, "attack": attack, "proof_steps": steps,
                         "hypothesis_ledger": ledger, "cross_statement": cross},
              "alternate_readings": alts or [], "prover_hint": prover, "prover_note": pnote,
              "new_claim_suggested": newc})


rev("C01", "NO_DEFECT_FOUND", False, 0.85, "prove",
    "Two inclusions: uniform limits of holomorphic polynomials are killed by CR fields (distributionally); local Taylor series of a holomorphic extension converge uniformly on M ∩ (small closed polydisc).",
    "M a C^ℓ real submanifold, ℓ ≥ 1; for each k ≤ ℓ: CR_P^k(M) ⊂ CR^k(M) and CR_H(M) ⊂ CR_P^k(M).",
    "Boundary k = ℓ: F|_M is C^ℓ for F holomorphic, so CR_H ⊂ C^k exactly for k ≤ ℓ, the stated range; k = ω only when ℓ = ω, where restrictions of holomorphic functions to a real-analytic M are real-analytic. k = 0 trivial. No breaking instance.",
    "Step 1 CR_P ⇒ CR (via C05): OK (L P_j = 0 since L_q ∈ T^{0,1}_q and P_j holomorphic; uniform convergence passes to the distributional pairing). Step 2 CR_H ⇒ CR_P: OK (Taylor series of F converges uniformly on a closed polydisc inside its domain; K = M ∩ polydisc is a compact neighbourhood of q in M). Step 3 regularity of CR_H = regularity of M (l. 41): OK for k ≤ ℓ.",
    "ℓ ≥ 1 used to make CR vector fields meaningful; k ≤ ℓ used only for CR_H ⊂ C^k. No unstated assumption.",
    "Consistent with l. 41 ('CR_H functions are always of the same regularity as the manifold') and with C05/C06.",
    "Both inclusions follow from the remarks at l. 45. Only technicality: distributional $Lf$ for continuous coefficients on a $C^1$ manifold needs a convention (Def. 2.1(i) leaves it implicit); the inclusion holds under any standard convention because $Lf$ is the limit of $LP_j = 0$.")

rev("C02", "NO_DEFECT_FOUND", False, 0.55, "unclear",
    "Existence claim proved only by pointer to Theorems 5.1/8.1, not in the manuscript; check that the cited example has a CR function that is not locally a uniform limit of polynomials.",
    "∃ real-analytic M such that ∀ k ∈ {0,1,…,∞,ω}: CR^k(M) ⊋ CR_P^k(M).",
    "Plausibility: by l. 19, Section 8's M: w = z̄1 z2 is Levi-flat at CR points (image of ℝ^2 × ℂ), so CR functions need only be holomorphic along leaves and may depend arbitrarily (even real-analytically) on the leaf parameter, whereas CR_P functions extend through the disc hull; so Theorem 8.1 is a plausible witness, including k = ω. Not refutable from the manuscript.",
    "Proof is the pointer '(ii) See Theorem 5.1 or Theorem 8.1.' — cited theorems absent (GAP: unverifiable, not WRONG).",
    "No hypotheses.",
    "l. 49 cites 'Theorem 5.1 or Theorem 9.1' for failure of the Baouendi–Trèves conclusion for CR_P functions; that is a different statement (no fixed-neighbourhood approximation inside CR_P), so the differing references (8.1 vs 9.1) are not inconsistent. l. 79 cites Theorems 5.1, 7.1, 9.1 for fixed-neighbourhood approximation of CR_H without fixed-neighbourhood extension; unverifiable whether Section 5 also contains a non-CR_P CR function.",
    "Hint (cross-reference inconsistency l. 49 vs l. 60) examined and not confirmed: the two references support different statements. Cited theorems are not in the manuscript.",
    alts=["'for every k' read as one M working for all k simultaneously (literal quantifier order) vs one M per k; the Section 8 example plausibly works uniformly."])

rev("C03", "NO_DEFECT_FOUND", False, 0.55, "unclear",
    "Pointer to Theorem 7.1 (hyperbolic flat Bishop surfaces), outside the manuscript; need a real-analytic CR_P function that is not locally a restriction of a holomorphic function.",
    "∃ real-analytic M with CR_H(M) ⊊ CR_P^ω(M).",
    "CR_H(M) ⊂ CR_P^ω(M) holds by (i) with ℓ = ω, so only strictness is at stake. Severi (l. 47) forbids a witness on a CR manifold, so M must be CR singular; Section 7 (flat hyperbolic Bishop surfaces) is consistent. Nothing to refute from the manuscript.",
    "Proof is '(iii) See Theorem 7.1.' — unverifiable pointer (GAP).",
    "No hypotheses.",
    "l. 79 lists Theorem 7.1 among results where CR_H has fixed-neighbourhood approximation without fixed-neighbourhood extension — consistent. No contradiction with C06 (Severi needs M CR).",
    "No defect found; cited result absent from the manuscript.")

rev("C04", "NO_DEFECT_FOUND", False, 0.7, "prove",
    "Topological core: η ↦ dim T^{0,1}_η M is upper semicontinuous and integer valued; on any open set its minimum is attained and locally constant, so M_CR is dense; open by definition.",
    "For a C^1 submanifold M, M_CR is open and dense in M; consequently a continuous f is CR on M iff f|_{M_CR} is CR on M_CR.",
    "Upper semicontinuity: T^{0,1}_η M = (ℂ⊗T_ηM) ∩ T^{0,1}_ηℂ^n; the dimension of the intersection of a continuously varying subspace with a fixed one can only drop nearby. Checked on Bishop w=|z|^2 (singular set {0}) and w = z̄1 z2 (singular set {z2 = 0}), both closed nowhere dense.",
    "Open: OK (definition). Dense: OK (u.s.c. integer function). 'Therefore f CR iff f|M_CR CR': ⇒ OK. ⇐ GAP for merely continuous f: Lf is a distribution supported on the closed nowhere-dense set M \\ M_CR, which may have positive measure for C^1 M; its vanishing needs an argument (for C^1 f immediate by continuity and density).",
    "C^1 used for tangent spaces and continuity of η ↦ T_ηM. The 'iff' silently uses that Lf cannot be supported on the CR singular set.",
    "Consistent with Definition 2.1(i) and l. 29.",
    "Script `checks/C04_cr_dimension.py` output: `Bishop w=|z|^2 (n=1) dG/dzbar = [z1]  rank drops where [{z1: 0}]`, random points `dim T01 = 0`; `w=zbar1*z2 (n=2) dG/dzbar = [z2, 0]  rank drops where [{z2: 0}]`, random points `dim T01 = 1`. Openness/density correct. The 'iff' is a GAP only for continuous f with a fat singular set; continuous CR vector fields are forced into limits of the generic $T^{0,1}$ at singular points, and no concrete counterexample was found, so no finding.",
    checks=["checks/C04_cr_dimension.py"])

rev("C05", "NO_DEFECT_FOUND", False, 0.85, "prove",
    "CR_P ⇒ CR: pair with test functions, L P_j = 0, pass to the uniform limit. CR_H ⇒ CR_P: Taylor polynomials of F at q converge uniformly on a closed polydisc in the domain; K = M ∩ polydisc.",
    "(a) f ∈ CR_P(M) ⇒ Lf = 0 distributionally for every CR vector field L; (b) f ∈ CR_H(M) ⇒ f ∈ CR_P(M).",
    "Lead (K must lie inside the polydisc of convergence) is met by choosing K = M ∩ closed polydisc of radius below the convergence polyradius; this is a compact neighbourhood of q in M since M is embedded, hence locally closed. No failing instance.",
    "(a) OK — holomorphic polynomials are annihilated by any vector in T^{0,1}; the pairing is continuous under uniform convergence on K (test functions supported in int K). (b) OK — standard.",
    "C^1 used only to define L. Nothing unstated.",
    "Feeds C01 exactly as used there.",
    "No defect.")

rev("C06", "NO_DEFECT_FOUND", False, 0.85, "prove",
    "Severi: real-analytic CR functions on a real-analytic CR submanifold extend holomorphically locally; combine with Theorem 2.3(i) at ℓ = ω.",
    "M real-analytic and CR ⇒ CR^ω(M) = CR_P^ω(M) = CR_H(M).",
    "Non-generic CR M: a real-analytic CR M lies locally in a complex submanifold in which it is generic, so Severi applies there and the extension extends to ℂ^n via a holomorphic retraction. CR_H ⊂ CR_P^ω ⊂ CR^ω is Theorem 2.3(i) with k = ℓ = ω; Severi gives CR^ω ⊂ CR_H. No counterexample.",
    "Severi ⇒ CR^ω ⊂ CR_H: OK (cited); reverse inclusions from C01: OK.",
    "real-analytic (needed for Severi and CR_H ⊂ C^ω) and CR (needed for Severi): both used.",
    "Consistent with C01 and C03 (C03's witness must be CR singular).",
    "No defect.")

rev("C07", "NO_DEFECT_FOUND", False, 0.8, "prove",
    "Baouendi–Trèves gives CR ⊂ CR_P (K independent of f) on CR submanifolds; CR_P ⊂ CR on every C^1 submanifold; intersect with C^k.",
    "M CR submanifold of class C^2 ⇒ for every k, CR^k(M) = CR_P^k(M).",
    "'for all k' includes k > ℓ = 2 (∞, ω): both inclusions are function-class statements intersected with C^k, so they hold for every k; CR_P ⊂ CR does not need k ≤ ℓ (only the CR_H inclusion of (i) does). BT applies to continuous CR functions; the C^2 regularity is the paper's citation of [2].",
    "BT ⇒ CR ⊂ CR_P: OK as cited. CR_P ⊂ CR: OK by C05.",
    "C^2 and CR are BT's hypotheses (as quoted in l. 49).",
    "l. 49's later remark (BT conclusion fails for CR_P at CR singularities) concerns CR singular M; no conflict.",
    "No defect; the regularity hypothesis of BT is taken from the citation.")

q = "If \\( M \\) is simply connected, the result follows by the monodromy theorem."
rev("C08", "PROOF_DEFECT", True, 0.62, "unclear",
    "Generic case: glue unique local extensions over a thin neighbourhood whose overlaps are connected and meet M. Non-generic simply connected case: monodromy not applicable as stated; need a different gluing argument (vanishing of the cocycle of extensions differing by functions vanishing on M) or a counterexample.",
    "M ⊂ ℂ^n C^1 real submanifold, and (A) M generic at every CR point, or (B) M simply connected. Then ∀ f ∈ CR_H(M) ∃ open U ⊃ M and F ∈ O(U) with F|_M = f.",
    "Case (A): a holomorphic function vanishing on a generic C^1 submanifold near p vanishes near p, so local extensions are unique at the dense CR points; gluing on a suitably thin neighbourhood works — fillable GAP. Case (B) with M non-generic (e.g. any real curve in ℂ^2, nowhere generic): local extensions are unique only modulo holomorphic functions vanishing on M, so there is no canonical germ to continue.",
    "Generic case 'extension is unique locally at each CR point; as those points are dense, the extension is unique everywhere, and the result follows' — GAP (needs a neighbourhood U whose overlaps of local domains are connected and meet M; standard). Simply connected case 'follows by the monodromy theorem' — WRONG as written: the monodromy theorem needs a germ admitting unique analytic continuation along every path in a simply connected open domain. Here the paths live in M, not an open domain, and when M is non-generic a germ F_q extending f, continued analytically along a path in M, need not keep restricting to f nor be continuable (F_q − F_p is holomorphic, vanishes on M, may have singularities accumulating at M), while switching to the local extension F_p at each step is not analytic continuation.",
    "'Simply connected' is used only through the monodromy theorem, which silently assumes unique continuation of extensions, i.e. genericity — the hypothesis case (B) is meant to drop. If M is generic, (B) is subsumed by (A).",
    "Depends on C04 (density of M_CR) for case (A): consistent. Example 3.14 picks a global branch of √z3 on a simply connected thickening — a global choice, not a gluing of local extensions, so it does not support (B).",
    "The proof of case (B) applies the monodromy theorem where its hypothesis (a uniquely continuable germ along paths in a simply connected open set) fails whenever M is non-generic — the only situation in which (B) adds anything to (A). No counterexample to the conclusion was constructed, so this is a proof defect of uncertain severity, not a refuted statement.",
    sev="minor", cat="Misapplied result", loc="proof of Lemma 2.4, second sentence (l. 68)", quote=q,
    newc="Lemma 2.4 case (B): M simply connected and non-generic at some CR points ⇒ every CR_H function has a global holomorphic extension to a neighbourhood of M.")

json.dump({"reviews": R}, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(R))
