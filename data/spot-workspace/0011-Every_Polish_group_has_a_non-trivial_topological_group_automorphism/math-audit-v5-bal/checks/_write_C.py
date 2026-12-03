import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(os.path.dirname(AUD), 'paper.md'), encoding='utf-8').read()
Q21 = "extend it to a \\(\\mathbb{Z}_2\\)-automorphism of \\( H \\) by setting \\( \\varphi(y) = y \\) for \\( y \\in Y \\)"
Q15 = "take any non-trivial automorphism \\( \\varphi \\) of \\( \\text{span}\\{x_i\\}_{i<n} \\) and extend it to a \\(\\mathbb{Z}_2\\)-automorphism of \\( H \\) by setting \\( \\varphi(y) = y \\) for \\( y \\in Y \\)"
for q in (Q21, Q15):
    assert q in paper, q

cantor = ("Script `checks/C21_span_meets_L.py`: $G=\\mathbb Z_2^\\omega$, $L=\\mathrm{span}\\{e_0,e_1,e_2\\}$, "
          "$K=\\{v:v_0=\\dots=v_5=0\\}$, $U=A+K$ with $A\\subseteq\\mathbb Z_2^6$ whose tails (coords 3,4,5) run bijectively "
          "over $\\mathbb Z_2^3$, heads $h(e_3+e_4)=e_0$, $h(e_3+e_5)=e_1$, $h(e_4+e_5)=e_2$, all other heads 0. Output:\n```\n"
          "pairwise sums avoid L\\{0}: True\nL+A = Z_2^6 (U maximal, F_L empty): True\n"
          "span(A) = Z_2^6 (so span(U)=G contains L): True | L subset span(A): True\n```\n"
          "So $U$ is open, $0\\in U$, satisfies Lemma 2.3(1),(2) and is even $\\subseteq$-maximal in $\\mathcal P$ "
          "(since $L+U=G$, any $w\\notin U$ has $w+u\\in L\\setminus\\{0\\}$ for some $u\\in U$), yet "
          "$\\mathrm{span}(Y)=\\mathrm{span}(U)=G\\supseteq L$.")
malg = ("Choice-independent witness: $G=\\mathrm{MALG}([0,1],\\lambda)$ (measurable sets mod null, group operation $\\triangle$, "
        "metric $\\lambda(A\\triangle B)$) is a Boolean Polish group of cardinality $\\mathfrak c$ and is path-connected "
        "($t\\mapsto A\\cap[0,t]$). For any open 0-neighbourhood $U$, $\\mathrm{span}(U)$ is an open, hence clopen, subgroup, "
        "so $\\mathrm{span}(U)=G$. As $U\\subseteq\\mathrm{span}(Y)$ (C19), $\\mathrm{span}(Y)=G\\supseteq L$, so any additive map "
        "fixing $Y$ pointwise is $\\mathrm{id}_G$ and cannot act non-trivially on $L$. The construction fails for every choice "
        "of $\\{x_i\\}$, $U$, $Y$.")

R = []


def rv(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=[], alternate_readings=[], new_claim_suggested=None)
    base.update(k)
    R.append(base)


rv(claim_id="C15", outcome="PROOF_DEFECT", error_detected=True, confidence=0.9, severity="critical",
   category="Invalid inference",
   defect_location="proof of Theorem 1.1, l. 112 (definition of the extension of φ to H)", exact_quote=Q15,
   evidence=("The proof defines $\\varphi$ on $H=\\mathrm{span}(Y\\cup\\{x_i\\})$ as an arbitrary non-trivial automorphism on "
             "$L=\\mathrm{span}\\{x_i\\}$ and as the identity on $Y$. That is well defined only if $\\mathrm{span}(Y)\\cap L=\\{0\\}$. "
             "Line 108 only shows $U\\cap L=\\{0\\}$ (in fact $(U+U)\\cap L=\\{0\\}$), which says nothing about sums of three or "
             "more elements of $Y$. In fact $\\mathrm{span}(Y)\\supseteq U$ is an open subgroup, and by Lemma 2.3(2) $L+U$ is dense. "
             "So whenever $L\\subseteq\\mathrm{span}(U)$, one gets $H=\\mathrm{span}(Y)=G$, and the only additive map fixing $Y$ is the identity.\n\n"
             + malg + "\n\n" + cantor +
             "\n\nThis does not refute the theorem's statement: MALG has non-trivial topological automorphisms induced by "
             "measure-preserving maps. But the paper's proof does not establish the theorem. Its strategy is an automorphism "
             "that fixes an open neighbourhood pointwise, and on every connected Boolean Polish group such an automorphism "
             "must be the identity."),
   checks=["checks/C21_span_meets_L.py"],
   counterexample=("To the proof, not the statement: in G = MALG([0,1]), a connected Boolean Polish group, span(Y)=G for "
                   "every U. Also an explicit U in the Cantor group Z_2^ω with span(U)=G (checks/C21_span_meets_L.py)."),
   passes={"restate": "∀ Polish G with |G|>2, ∃ a topological automorphism φ ≠ id.",
           "attack": "The statement holds for Z_2^ω, for MALG and for locally compact groups (Barit–Renaud). No counterexample to the statement found.",
           "proof_steps": "reduction (C16): not reviewed here; U from Lemma 2.3: OK; U infinite: OK; U∩L={0}: OK; U⊆span(Y): OK; H dense: OK; extension of φ to H: WRONG (ill-defined, and impossible when L⊆span Y); φ homeomorphism: OK if φ exists; Lemma 2.2 application: OK if φ exists.",
           "hypothesis_ledger": "The proof silently needs span(Y)∩span{x_i}={0}, i.e. Y∪{x_i} independent. It is not stated, not proved, and false in general.",
           "cross_statement": "C18 gives only U∩L={0}, but C21 uses the much stronger span(U)∩L={0}."},
   alternate_readings=["'Consider an identity neighbourhood U as in Lemma 2.3' may mean any U satisfying (1) and (2), or a Zorn-maximal U. The proof fails under both readings: the Cantor-group U is maximal, and MALG fails for every U."],
   prover_hint="unclear",
   prover_note="The statement is plausibly true but the paper's proof is broken. Do not try to prove it along the paper's construction.")

rv(claim_id="C17", confidence=0.93,
   evidence=("A discrete Polish space is countable, so a Polish group of cardinality $\\mathfrak c$ is not discrete. In a $T_1$ group, "
             "a finite open set $U\\ni 0$ would make $\\{0\\}=U\\setminus(U\\setminus\\{0\\})$ open, so $G$ would be discrete. "
             "Hence every open 0-neighbourhood is infinite."),
   passes={"restate": "G Polish, |G|=𝔠, U open, 0∈U ⇒ U infinite.",
           "attack": "Countable Polish groups can be discrete, but |G|=𝔠 excludes them.",
           "proof_steps": "G not discrete: OK; finite open neighbourhood ⇒ {0} open: OK",
           "hypothesis_ledger": "Uses Hausdorff and separability (a discrete separable space is countable).",
           "cross_statement": "Consistent with C04."},
   prover_hint="prove", prover_note="A finite open set containing 0 in a T1 space makes {0} open, and a discrete separable space is countable.")

rv(claim_id="C18", confidence=0.93,
   evidence=("If $x\\in U\\cap L$ with $x\\neq0$, then $x\\in(0+U)\\cap(x+U)$ because $0\\in U$, which contradicts Lemma 2.3(1). So "
             "$U\\cap L=\\{0\\}$, and every $t\\in U\\setminus\\{0\\}$ lies outside $L$. Correct as stated. Note that this is a "
             "one-element statement: it does NOT give $\\mathrm{span}(U)\\cap L=\\{0\\}$, which C21 later needs."),
   passes={"restate": "0∈U and (x+U)∩(x'+U)=∅ for distinct x,x'∈L ⇒ U∩L={0}.",
           "attack": "No counterexample. The Cantor-group U also has U∩L={0}.",
           "proof_steps": "single step: OK", "hypothesis_ledger": "Uses 0∈U and item (1).",
           "cross_statement": "C21 stretches it beyond what it says."},
   prover_hint="prove", prover_note="For x ∈ U∩L with x≠0, x ∈ (0+U) ∩ (x+U).")

rv(claim_id="C19", confidence=0.95,
   evidence=("Standard. If $u\\in U\\setminus\\mathrm{span}(Y)$, then $Y\\cup\\{u\\}\\subseteq U$ is independent and strictly larger than $Y$. "
             "A maximal $Y$ exists by Zorn, since the union of a chain of independent sets is independent."),
   passes={"restate": "Y⊆U maximal independent ⇒ U⊆span(Y).", "attack": "none", "proof_steps": "OK",
           "hypothesis_ledger": "Nothing needed beyond a vector space over Z_2.",
           "cross_statement": "l. 132 says AC is used to get Y; Zorn is equivalent, so this is consistent."},
   prover_hint="prove", prover_note="If u∉span Y, inserting u keeps the set linearly independent (linearIndependent_insert).")

rv(claim_id="C20", confidence=0.93,
   evidence=("$U\\subseteq\\mathrm{span}(Y)\\subseteq H$ and $L\\subseteq H$, so $L+U\\subseteq H$. That $G\\setminus(L+U)$ has empty "
             "interior means $L+U$ is dense, and a superset of a dense set is dense."),
   passes={"restate": "interior(G∖(L+U))=∅ and L+U⊆H ⇒ H dense.", "attack": "none", "proof_steps": "OK",
           "hypothesis_ledger": "Uses C19 and Lemma 2.3(2).", "cross_statement": "consistent"},
   prover_hint="prove", prover_note="Use interior_compl / dense_iff_closure_eq, then Dense.mono.")

rv(claim_id="C21", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.93, severity="critical",
   category="Invalid inference", defect_location="proof of Theorem 1.1, l. 112", exact_quote=Q21,
   evidence=("Setting 'φ on span{x_i}, φ(y)=y on Y' defines a $\\mathbb Z_2$-linear map on $H$ only if $\\mathrm{span}(Y)\\cap L=\\{0\\}$ "
             "(or if φ fixes $\\mathrm{span}(Y)\\cap L$). The paper never proves this. It only has $U\\cap L=\\{0\\}$ (C18), and "
             "the condition is false in general:\n\n" + malg + "\n\n" + cantor +
             "\n\nSo for these valid choices, no linear $\\psi:H\\to G$ with $\\psi|_Y=\\mathrm{id}$ can differ from the identity on any $x_i$."),
   missing_hypothesis="span(Y) ∩ span{x_i} = {0} (equivalently, Y ∪ {x_i} linearly independent)", stated_elsewhere=None,
   counterexample=("G = MALG([0,1],λ) with any independent x_0,x_1,x_2 and any U, Y: span(Y)=G. Concretely in G=Z_2^ω, the "
                   "U = A+K of checks/C21_span_meets_L.py has span(U)=G."),
   checks=["checks/C21_span_meets_L.py"],
   passes={"restate": "Every non-trivial φ∈GL(L) has a linear extension to H=span(Y)+L that fixes Y.",
           "attack": "In a connected Boolean Polish group span(U)=G, so the claim fails. The explicit Cantor-group U also makes it fail.",
           "proof_steps": "extension asserted without argument: WRONG",
           "hypothesis_ledger": "Needs Y∪{x_i} independent. This is unstated and false.",
           "cross_statement": "C18 (U∩L={0}) is mistaken for span(U)∩L={0}."},
   alternate_readings=["Weaker reading (only some non-trivial φ, one that fixes span(Y)∩L): it still fails when L ⊆ span(Y), as in both witnesses."],
   prover_hint="refute",
   prover_note="Witness: the Cantor group with U = A+K from the script (span U = G), or MALG. Then any ψ fixing Y fixes all of G.")

rv(claim_id="C22", confidence=0.75,
   evidence=("Conditional on C21. If φ is an additive bijection of $H$ fixing $Y$, it fixes $\\mathrm{span}(Y)\\supseteq U$ pointwise. "
             "So φ is the identity on the open 0-neighbourhood $U\\cap H$ of $H$. An additive map that is the identity near 0 is "
             "continuous at 0, hence continuous, and the same holds for $\\varphi^{-1}$. The step is valid; what fails is its "
             "premise, the existence of φ (see C21). Minor: the text writes $U\\cap V$ where $U\\cap V\\cap H$ is meant."),
   passes={"restate": "φ additive bijection of H with φ|U∩H = id ⇒ φ is a homeomorphism of H.",
           "attack": "none for the implication", "proof_steps": "OK, given that φ exists",
           "hypothesis_ledger": "Uses U⊆span(Y) (C19).", "cross_statement": "Its premise, from C21, is false in general."},
   prover_hint="prove", prover_note="Prove the conditional form: an additive map equal to id on a 0-neighbourhood is continuous.")

rv(claim_id="C23", confidence=0.75,
   evidence=("Conditional on C20 and C22. Lemma 2.2 (Polish G, dense subgroup H, topological automorphism of H) gives an extension "
             "$\\bar\\varphi$ that agrees with φ on $H\\supseteq L$, so $\\bar\\varphi$ is non-trivial. Lemma 2.2 itself is fine: "
             "Polish groups are Raikov-complete and continuous homomorphisms are uniformly continuous. The application is "
             "correct, but the φ it is applied to need not exist (C21)."),
   passes={"restate": "Lemma 2.2 applied to dense H and a non-trivial φ ∈ Aut_top(H) ⇒ a non-trivial extension to G.",
           "attack": "none", "proof_steps": "OK, given that φ exists",
           "hypothesis_ledger": "The hypotheses of Lemma 2.2 (Polish G, dense H) are met.",
           "cross_statement": "Depends on C21, which fails."},
   prover_hint="prove", prover_note="The extension restricted to H is φ, so φ≠id on H gives an extension ≠ id.")

out = os.path.join(AUD, 'audit', 'adversary_C.json')
json.dump({"reviews": R}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("ok", len(R), out)
