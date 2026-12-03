import json
P=r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0049-The_interplay_between_additive_and_symmetric_large_sets_and_their_combinatorial_applications\paper.md"
OUT=r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0049-The_interplay_between_additive_and_symmetric_large_sets_and_their_combinatorial_applications\math-audit-v5-bal\audit\adversary_a3.json"
paper=open(P,encoding='utf-8').read()
CH=["checks/C17_C24_odot_checks.py"]
OUTP=("Script output: `t absorbing: t t` (t ⊙_t b = b ⊙_t t = t symbolically); `4 odot_2 1 = 0`; "
      "`{t} syndetic in (Z,odot_t) via F={t}`; `t=n=1 image of B=[-20,20]: [1]`; "
      "`C23: t=0,s=2,A=Z: 1 in A: True  1 in s odot C: False`.")
def R(**k):
    base=dict(outcome=None,error_detected=False,confidence=0.0,severity=None,category=None,defect_location=None,
              exact_quote=None,evidence="",missing_hypothesis=None,stated_elsewhere=None,counterexample=None,
              checks=CH,passes={},alternate_readings=[],prover_hint="unclear",prover_note="",new_claim_suggested=None)
    base.update(k)
    if base["exact_quote"] is not None:
        assert base["exact_quote"] in paper, base["claim_id"]
    return base
K_ARG=("$t$ is absorbing for $\\odot_t$: $t\\odot_t b=tb-t(t+b)+t^2+t=t$ (verified symbolically). Hence for every $p\\in\\beta\\mathbb Z$, "
       "$e_t\\odot_t p=p\\odot_t e_t=e_t$ ($A\\in e_t\\odot_t p\\iff t^{-1}A\\in p\\iff t\\in A$, since $t^{-1}A\\in\\{\\mathbb Z,\\emptyset\\}$; symmetric for $p\\odot_t e_t$). "
       "So $\\{e_t\\}$ is a two-sided ideal and $K(\\beta\\mathbb Z,\\odot_t)=\\{e_t\\}$ (for $t=0$: $K(\\beta\\mathbb Z,\\cdot)=\\{e_0\\}$). "
       "But $\\{t\\}\\in e_t$ and a finite set is not additively piecewise syndetic (a finite union of translates of a finite set is finite, hence not thick), "
       "so $e_t\\notin cl(K(\\beta\\mathbb Z,+))$ and $E_t=\\emptyset$ for every $t$.")
rv=[]
rv.append(R(claim_id="C17",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.88,severity="critical",category="Counterexample",
  defect_location="Theorem 3.3 statement (l. 167); also the cited fact at l. 163 and the t = 0 case at l. 169",
  exact_quote="For every t ∈ ℤ, E_t = cl(K(βℤ, +)) ∩ K((βℤ, ⊙t)) ≠ ∅.",
  evidence=K_ARG+" The ℕ result of [4] ($cl K(\\beta\\mathbb N,+)\\cap K(\\beta\\mathbb N,\\cdot)\\ne\\emptyset$) does not transfer to ℤ because 0 is absorbing in $(\\mathbb Z,\\cdot)$; the paper's l. 163 restatement on ℤ is already false, and 'For t = 0, the result is immediate from [4]' fails. "+OUTP,
  counterexample="Every t ∈ ℤ: K(βℤ,⊙t) = {e_t} (principal ultrafilter at the absorbing element t), and e_t ∉ cl(K(βℤ,+)) since {t} is not additively PS; so E_t = ∅.",
  passes={"restate":"∀t∈ℤ, cl K(βℤ,+) ∩ K(βℤ,⊙t) ≠ ∅; plus E_t is a left ideal of K(βℤ*,⊙t).",
          "attack":"Degenerate element: absorbing t forces K(βℤ,⊙t)={e_t}; claim fails for all t.",
          "proof_steps":"t=0 via [4]: WRONG (ℕ result, false on ℤ). t≠0 via C18: WRONG (see C18). 'follows directly': WRONG — a left ideal of βℤ* need not meet K(βℤ,⊙t).",
          "hypothesis_ledger":"No hypothesis excludes the absorbing element; the proof implicitly works in β(ℤ\\{t}) or a βℕ-like setting.",
          "cross_statement":"Consistent with the isomorphism h̃ (Thm 3.1/3.4): E_t = h̃(E_0) and E_0 = ∅ on ℤ."},
  alternate_readings=["Literal K(βℤ,⊙t): false for every t.",
                      "K(β(ℤ\\{t}),⊙t) = h̃(K(β(ℤ\\{0}),·)) — the probably intended reading; it reduces via h̃ to the t=0 analogue on ℤ\\{0}, plausible from [4] but not what is written.",
                      "'K(βℤ*,⊙t)' with ℤ* = ℤ\\{0}: ℤ\\{0} is not closed under ⊙t (4 ⊙_2 1 = 0), so K(βℤ*,⊙t) is undefined for t = 2."],
  prover_hint="refute",prover_note="Show {e_t} is an ideal of (βℤ,⊙t) (t absorbing) and {t} is not additively PS; Lean core: t ⊙t y = t for all y, and finite sets are not PS."))
rv.append(R(claim_id="C18",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.85,severity="critical",category="Missing case",
  defect_location="proof of Theorem 3.3, claim at l. 169 and the choice of n at l. 171",
  exact_quote="We claim that cl(K(βℤ, +)) is a left ideal of (βℤ*, ⊙t).",
  evidence="With ℤ* = ℤ\\{0} as defined at l. 165, for $t\\ne0$ we have $t\\in\\mathbb Z^*$ so $p=e_t\\in\\beta\\mathbb Z^*$, and $e_t\\odot_t q=e_t\\notin cl K(\\beta\\mathbb Z,+)$ for every $q$ (t absorbing; {t} finite, not PS). The proof's step 'Choose n ∈ ℤ* such that n⁻¹A ∈ q' allows n = t, where $n\\odot_t B=\\{t\\}$ (C20). Moreover ℤ\\{0} is not closed under ⊙t ($4\\odot_2 1=0$), so (βℤ*,⊙t) is not a semigroup for t=2. The excluded point should be t = h(0), not 0. Even granting the claim under the nonprincipal reading βℤ* = βℤ\\ℤ, 'our proposition directly follows' is invalid: a left ideal of βℤ\\ℤ does not meet K(βℤ,⊙t)={e_t}. "+OUTP,
  counterexample="t = 1 (or any t ≠ 0), p = e_t ∈ β(ℤ\\{0}), any q ∈ cl K(βℤ,+): p ⊙t q = e_t ∉ cl K(βℤ,+).",
  passes={"restate":"For t≠0, ∀p∈β(ℤ\\{0}), ∀q∈cl K(βℤ,+): p⊙t q ∈ cl K(βℤ,+).",
          "attack":"Principal p = e_t breaks it.",
          "proof_steps":"{n: n⁻¹A∈q}∈p: OK. choose n∈ℤ*: WRONG (needs n≠t). A = n⊙tB: should be ⊇, harmless. PS of (n−t)B+c: OK iff n≠t.",
          "hypothesis_ledger":"Needs n ≠ t, i.e. ℤ* replaced by ℤ\\{t}; not stated.",
          "cross_statement":"Contradicts the setting of C17: K(βℤ,⊙t) = {e_t}."},
  alternate_readings=["βℤ* = β(ℤ\\{0}) (paper's definition): false at p = e_t, t≠0.",
                      "βℤ* = βℤ\\ℤ (nonprincipal): left-ideal claim true (choose n ≠ t inside a member of p avoiding t), but the deduction of Thm 3.3 still fails.",
                      "β(ℤ\\{t}): true."],
  prover_hint="refute",prover_note="Witness p = e_t: reduce to t ⊙t y = t for all y and {t} not additively PS."))
rv.append(R(claim_id="C19",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.97,
  evidence="Symbolic check: $n\\odot_t x-(t(t+1)-tn+(n-t)x)=0$. Script: `C19 identity residual: 0`.",
  passes={"restate":"∀t,n,x∈ℤ: n⊙t x = t(t+1) − tn + (n−t)x.","attack":"polynomial identity; sympy residual 0.","proof_steps":"single expansion OK","hypothesis_ledger":"none","cross_statement":"matches l. 137 definition ⊙t = ⊙_{1,−t}."},
  prover_hint="prove",prover_note="unfold odotT; ring."))
rv.append(R(claim_id="C20",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.9,severity="critical",category="Missing case",
  defect_location="proof of Theorem 3.3, l. 171",
  exact_quote="Choose n ∈ ℤ* such that n⁻¹A ∈ q",
  evidence="For n = t ≠ 0 (allowed, since t ∈ ℤ*), $n\\odot_t B=\\{t(t+1)-t^2+0\\cdot x\\}=\\{t\\}$ for every B, which is finite, hence not additively PS. Script: `t=n=1 image of B=[-20,20]: [1]`. For n ≠ t the set is $c+(n-t)B$, and a nonzero dilate plus translate of a PS set is PS (if $T=\\bigcup_{f\\in F}(B-f)$ contains intervals $[a,a+L]$ then $\\bigcup_{f\\in F,0\\le j<|m|}(mB-mf-j)$ contains intervals of length $|m|L$), so the claim holds exactly under n ≠ t. The paper nowhere excludes n = t.",
  missing_hypothesis="n ≠ t (equivalently n ∈ ℤ\\{t} rather than ℤ\\{0})",stated_elsewhere=None,
  counterexample="t = n = 1, B = ℤ: n ⊙_1 B = {1}, not additively piecewise syndetic.",
  passes={"restate":"∀t, ∀n≠0, ∀B additively PS: n⊙t B additively PS.","attack":"n = t collapses the image to {t}.","proof_steps":"via C19 identity OK; 'is again PS' WRONG when n−t = 0.","hypothesis_ledger":"needs n ≠ t, not stated","cross_statement":"t = h(0) is the absorbing element; the paper excluded 0 instead of t."},
  prover_hint="refute",prover_note="Witness t=n=1, B=univ: image {1}; show a finite set is not PS (a thick set contains arbitrarily long intervals)."))
rv.append(R(claim_id="C21",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.8,
  evidence="h̃(p) = p + t is a homeomorphism of βℤ and simultaneously an isomorphism (βℤ,+)→(βℤ,⊕t) and (βℤ,·)→(βℤ,⊙t); isomorphisms carry K to K and idempotents to idempotents, homeomorphisms carry closures to closures, and a bijection commutes with ∩. So the identity holds. On ℤ both sides are empty: K(βℤ,·)=E(K(βℤ,·))={e_0}, and e_0 ∉ cl E(K(βℤ,+)) ({0} not central) — the identity is true but vacuous (relevant to how §4 uses it). The proof is muddled but not wrong: the claim argument ('h(ℤ)=ℤ is central', 'there exists B ∈ p with h(B) ⊆ A') is a roundabout transport of structure; the final display drops 'cl' (typo).",
  passes={"restate":"∀t: h̃[cl E(K(βℤ,+)) ∩ E(K(βℤ,·))] = cl E(K(βℤ,⊕t)) ∩ E(K(βℤ,⊙t)).","attack":"both sides = ∅ since E(K(βℤ,·)) = {e_0}; identity survives.","proof_steps":"h̃ iso: OK; claim on closures: OK (GAP in wording); h̃[E(K(·))] = E(K(⊙t)): OK; final display: missing cl (typo).","hypothesis_ledger":"none","cross_statement":"Combined with C17: the intersection is empty on ℤ, so any later use asserting nonemptiness is suspect."},
  prover_hint="prove",prover_note="Transport of structure along the homeomorphic isomorphism p ↦ p + t; no Stone–Čech API in Mathlib, informal only."))
rv.append(R(claim_id="C22",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.92,severity="critical",category="Counterexample",
  defect_location="Theorem 3.5 statement (l. 187); proof step l. 193",
  exact_quote="Let t ∈ Z, and A be a syndetic set in (Z, ⊙t). Then A is additively piecewise syndetic.",
  evidence="A = {t}: with F = {t}, $t^{-1}A=\\{y:t\\odot_t y=t\\}=\\mathbb Z$, so A is ⊙t-syndetic (Def 2.3). A is finite, hence not additively PS. Holds for every t (t = 0: {0} is multiplicatively syndetic in ℤ). Script: `{t} syndetic in (Z,odot_t) via F={t}`. In the proof the chosen s with central C = s⁻¹A can be s = t (C = ℤ), and then (s−t)·C = {0}: step C24 fails. "+OUTP,
  counterexample="t arbitrary (e.g. t = 1), A = {t}, F = {t}.",
  passes={"restate":"∀t, ∀A⊆ℤ: (∃ finite F, ∀y ∃x∈F, x⊙t y ∈ A) → A additively PS.","attack":"absorbing element t gives A = {t}.","proof_steps":"cover ⇒ some t_i⁻¹A central: OK (partition regularity). A = s⊙tC: only ⊇ (C23), harmless. (s−t)C central: WRONG if s = t (C24). translate of central is PS: OK.","hypothesis_ledger":"needs s ≠ t; not stated; the ℕ result [3, Thm 6.1] does not transfer to ℤ.","cross_statement":"Same absorbing-element defect as C17/C18/C20."},
  prover_hint="refute",prover_note="Witness A = {t}, F = {t}: t ⊙t y = t by ring; {t} finite so not PS."))
rv.append(R(claim_id="C23",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.88,severity="minor",category="Invalid inference",
  defect_location="proof of Theorem 3.5, display at l. 191",
  exact_quote="A = s ⊙t C = t(t+1) - ts + {(s-t)·y : y ∈ C} = t(t+1) - ts + (s-t)·C.",
  evidence="With C = s⁻¹A one only has $s\\odot_t C\\subseteq A$. Counterexample t = 0, s = 2, A = ℤ: C = ℤ, s⊙₀C = 2ℤ ≠ ℤ (script: `1 in A: True  1 in s odot C: False`); also t=1, s=3, A=ℤ misses every even number. The second and third equalities are correct (C19). The proof survives with ⊇, since supersets of PS sets are PS — minor.",
  counterexample="t = 0, s = 2, A = ℤ: s ⊙_0 (s⁻¹A) = 2ℤ ≠ A.",
  passes={"restate":"A = s⊙t(s⁻¹A) = t(t+1) − ts + (s−t)C.","attack":"dilation by |s−t| ≥ 2 misses residues.","proof_steps":"first '=': WRONG (only ⊇); others OK.","hypothesis_ledger":"equality iff A ⊆ s⊙t ℤ.","cross_statement":"same ⊆/= slip as 'A = n ⊙t B' at l. 171."},
  prover_hint="refute",prover_note="Witness t=0, s=2, A=univ: 1 ∈ A but 1 ∉ 2ℤ; the ⊇ direction is provable."))
rv.append(R(claim_id="C24",outcome="MISSING_HYPOTHESIS",error_detected=True,confidence=0.88,severity="critical",category="Missing hypothesis",
  defect_location="proof of Theorem 3.5, l. 193",
  exact_quote="As C is central, (s-t)·C is central",
  evidence="If s = t then (s−t)·C = {0}, which is not central (finite). The proof's s is any element of the cover F with s⁻¹A central; s = t is possible whenever t ∈ F and t ∈ A (then t⁻¹A = ℤ, central), e.g. A = {t}, F = {t} (see C22). For s ≠ t the step is true: x ↦ mx (m ≠ 0) sends minimal idempotents of (βℤ,+) to minimal idempotents (and x ↦ −x is an automorphism), so mC is central, and translates of central sets are PS. The paper does not state s ≠ t anywhere.",
  missing_hypothesis="s ≠ t",stated_elsewhere=None,
  counterexample="s = t, C = ℤ: (s−t)·C = {0} not central.",
  passes={"restate":"C additively central ⇒ (s−t)C central ⇒ t(t+1)−ts+(s−t)C PS.","attack":"s = t.","proof_steps":"dilation preserves centrality for m≠0: OK (standard); m = 0: WRONG; translate of central is PS: OK.","hypothesis_ledger":"needs s ≠ t; not stated, and the proof cannot guarantee it.","cross_statement":"feeds the C22 counterexample."},
  prover_hint="refute",prover_note="As stated (no s≠t) refute with s=t, C=ℤ; with s≠t it is the standard 'dilates of central sets are central' fact."))
json.dump({"reviews":rv},open(OUT,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("ok",len(rv))
