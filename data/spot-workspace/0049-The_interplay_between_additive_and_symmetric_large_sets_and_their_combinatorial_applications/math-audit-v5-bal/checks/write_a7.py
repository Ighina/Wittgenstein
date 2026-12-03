import json, os
AD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = open(os.path.join(AD, '..', 'paper.md'), encoding='utf8').read()


def R(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.0, severity=None, category=None,
                defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None, stated_elsewhere=None,
                counterexample=None, checks=[], passes={}, alternate_readings=[], prover_hint="unclear",
                prover_note="", new_claim_suggested=None)
    base.update(k)
    return base


absorb = ("For $l=\\pm1$ and any $k$ (both satisfy $l\\mid k-1$), $-k/l\\in\\mathbb Z$ is an absorbing element of "
          "$(\\mathbb Z,\\odot_{l,k})$ (since $la+k=0$ there). The principal ultrafilter at $-k/l$ is then a two-sided ideal of "
          "$(\\beta\\mathbb Z,\\odot_{l,k})$, so $K(\\beta\\mathbb Z,\\odot_{l,k})=\\{\\widehat{-k/l}\\}$; since $cl(K(\\beta\\mathbb Z,+))$ "
          "contains no principal ultrafilter, $cl(K(\\beta\\mathbb Z,+))\\cap E(K(\\beta\\mathbb Z,\\odot_{l,k}))=\\emptyset$. "
          "Thm 4.8 assumes $l\\neq1$ (and silently also needs $l\\neq-1$: at $n=k$, $n\\odot_{-1,k}A=\\{k\\}$ is not syndetic). "
          "Script checks/C43_C46_specialisation.py: `l=1,k=-1: ... absorbing integer element -k/l=1: True`, "
          "`l=-1,k=0: ... absorbing 0: True`, `l=2,k=3: ... -3/2: False`.")
rev = []
rev.append(R(
    claim_id="C42", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
    category="Misapplied result",
    defect_location="proof of Thm 4.10 (l. 296), first sentence",
    exact_quote="From Theorem 4.8, let p ∈ cl(K(βℤ,+)) ∩ E(K(βℤ, ⊙_{l,k})), and A ∈ p.",
    evidence=("Thm 4.10 is stated for every $l\\mid k-1$ and its 'in particular' uses $l=1$; the proof invokes Thm 4.8, whose "
              "hypothesis is $l\\neq1$. " + absorb + " So for $l=\\pm1$ the ultrafilter $p$ of the proof does not exist. "
              "The **statement** survives: under the literal PR definition (l. 7) the identity $e=(1-k)/l\\in\\mathbb Z$ gives the "
              "trivial monochromatic solution $a=b=c=d=e$ for every $l\\mid k-1$ (script: `trivial sol at e: True` for all "
              "tested $(l,k)$); for $|l|\\ge2$ the proof is fine (Thm 4.8(1a) gives a left ideal, which contains minimal idempotents)."),
    checks=["checks/C43_C46_specialisation.py"],
    passes={"restate": "∀ l,k∈ℤ, l≠0, l|k−1: ∀ finite colouring of ℤ ∃ monochromatic a,b,c,d with a+b=2(c⊙_{l,k}d).",
            "attack": "Trivially true via a=b=c=d=e (identity). No counterexample to the statement.",
            "proof_steps": "pick p from Thm 4.8: WRONG for l=±1 (empty set), OK for |l|≥2 | PS⇒3-AP: OK | central⇒z=c⊙d: OK | Thm 4.9 join: OK (stated for βℕ, used on βℤ: GAP, standard)",
            "hypothesis_ledger": "l|k−1 used for integrality/identity; |l|≥2 needed by the proof but not stated; l≠0 implicit.",
            "cross_statement": "Thm 4.8 hypothesis l≠1 vs Thm 4.10 'every l' and its l=1 special case: inconsistent."},
    alternate_readings=["Non-trivial PR (distinct variables): for l=±1 still true via the ℕ result transported by a↦la+k, but not by the paper's argument."],
    prover_hint="prove", prover_note="Witness a=b=c=d=(1−k)/l for the literal statement; the l=±1 gap is in the proof only."))
rev.append(R(
    claim_id="C43", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.95, severity="critical",
    category="Sign/Arithmetic error",
    defect_location="Thm 4.10, 'In particular' clause (l. 294)",
    exact_quote="In particular, for l = 1; k = −1, a + b = 2(cd + c + d) is P.R.",
    evidence=("By Def 2.6, $c\\odot_{1,-1}d = cd-(c+d)+\\frac{(-1)^2-(-1)}{1}=cd-c-d+2$, so the specialisation is "
              "$a+b=2(cd-c-d+2)$, not $a+b=2(cd+c+d)$. Script: `l=1,k=-1: c odot d = c*d - c - d + 2`; residual "
              "`2*odot_{1,-1}-2(cd+c+d) = -4*c - 4*d + 4` (c=d=0: 4 vs 0). The displayed equation corresponds to $k=+1$: "
              "`l=1,k=1: c odot d = c*d + c + d`. That equation is still PR (k=1; also trivially a=b=c=d=0), but the stated "
              "specialisation is false."),
    counterexample="c=d=0: c ⊙_{1,-1} d = 2 while cd+c+d = 0",
    checks=["checks/C43_C46_specialisation.py"],
    passes={"restate": "(a+b)/2 = c⊙_{1,−1}d is the equation a+b=2(cd+c+d).", "attack": "Direct expansion refutes.",
            "proof_steps": "No proof; expansion WRONG (sign of k).", "hypothesis_ledger": "1 | −2 holds.",
            "cross_statement": "Same slip recurs in Cor 4.12 (C46); l=1 also lies outside Thm 4.8 (C42)."},
    prover_hint="refute", prover_note="Instantiate c=d=0: 2*(0 - 0 + 2) = 4 ≠ 0 = 2*(0+0+0)."))
rev.append(R(
    claim_id="C44", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85, severity="minor",
    category="Counterexample",
    defect_location="statement of Thm 4.11 (l. 300) admits l=±1; proof (l. 302), first sentence, picks a non-existent p",
    exact_quote="From Theorem 3.3, pick p ∈ cl(K(βℤ,+)) ∩ E(K(βℤ, ⊙_{l,k})).",
    evidence=(absorb + " Counterexample at $l=-1,k=0$ ($l\\mid k-1=-1$; $a\\odot b=-ab$) — equally $l=1,k=0$, which the paper "
              "itself allows in its special cases: central sets of $(\\mathbb Z,\\odot)$ are exactly the sets containing 0. "
              "Take $H(z_2,y_1)=z_2$ (every central set contains the solution $z_2=0$) and $G(z_1,x_1,x_2)=z_1-2x_2+x_1$ with "
              "$x_1\\ne x_2$ (every additively PS set contains a non-trivial 3-AP; side condition as in Cor 4.12). The joined "
              "system forces $z=0$, $x_1=2x_2$, $x_1\\neq x_2$; under the 2-colouring $\\{0\\}\\mid\\mathbb Z\\setminus\\{0\\}$ "
              "$z=0$ forces $x_1=x_2=0$, so no monochromatic solution. Script checks/C44_absorbing_counterexample.py: "
              "`monochromatic joined solutions in [-60,60]^2: []`. For $|l|\\ge2$ ($-k/l\\notin\\mathbb Z$) theorem and proof "
              "are fine. The proof also cites Thm 3.3 (about ⊙_t) where Thm 4.8 is meant."),
    missing_hypothesis="|l| ≥ 2 (equivalently l ∤ k, i.e. (ℤ,⊙_{l,k}) has no absorbing element)",
    stated_elsewhere="l ≠ 1 appears only as a hypothesis of Thm 4.8 / §4.2 (l. 234-236); l ≠ −1 nowhere; §4.3 explicitly uses l = 1.",
    counterexample="l=-1,k=0; H(z2,y1)=z2; G=z1-2x2+x1 with x1≠x2; colouring {0} | Z\\{0}",
    checks=["checks/C44_absorbing_counterexample.py", "checks/C43_C46_specialisation.py"],
    passes={"restate": "l|k−1; if every +PS set contains a G-solution and every ⊙-central set an H-solution then G(z,x)=0 ∧ H(z,y)=0 is PR.",
            "attack": "Absorbing element for l=±1 makes ⊙-central = 'contains −k/l', so the H-hypothesis is almost vacuous; explicit counterexample.",
            "proof_steps": "pick p: WRONG for l=±1, OK |l|≥2 | members PS ⇒ G: OK | p∈E(K(⊙)) ⇒ H: OK | Thm 4.9 join: OK",
            "hypothesis_ledger": "l|k−1 used for left-ideal property; |l|≥2 used but not stated.",
            "cross_statement": "Thm 4.8 needs l≠1; Thm 4.11 states no such restriction; Cor 4.12 special case uses l=1."},
    alternate_readings=["If 'central' is meant in βℤ\\ℤ or ℤ minus the absorbing element, l=±1 is repairable via the ℕ theory; the paper does not say so."],
    prover_hint="refute", prover_note="Refutation needs ultrafilter API; otherwise prove the |l|≥2 version and record the missing hypothesis."))
rev.append(R(
    claim_id="C45", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.62,
    evidence=("For rational/integer-valued P with P(0)=0 and |l|≥2 the route C47 + Thm 4.11 is valid. For l=±1 the proof inherits "
              "C44's defect (no such p), but the conclusion still holds by transporting the ℕ result "
              "(cl K(βℕ,+)∩E(K(βℕ,·))≠∅; members contain {a,a+d,a+P(d)} and {c,e,ce}, joined by Thm 4.9) via a↦la+k. "
              "The proof writes ⊕_{l,k} for ⊙_{l,k} (typo). Real coefficients (P(d)=√2·d) would force y=x, but the paper's class P "
              "(l. 214) has rational coefficients, so not a finding."),
    passes={"restate": "∀ l|k−1, P∈ℚ[X], P(0)=0: ∀ finite colouring ∃ monochromatic x≠y, z, w with x+P(y−x)=z⊙_{l,k}w.",
            "attack": "Real-coefficient reading fails; l=±1 proof route fails but conclusion survives.",
            "proof_steps": "C47: OK | Thm 4.11: OK for |l|≥2, WRONG for l=±1 (see C44)",
            "hypothesis_ledger": "P(0)=0 used so d≠0 pattern yields x≠y; coefficient ring implicit.",
            "cross_statement": "Defect sits in C44; special case C46 wrong."},
    alternate_readings=["P real-coefficient: false.", "P rational / integer-valued: true."],
    prover_hint="unclear", prover_note="Needs polynomial vdW for PS sets plus ultrafilter join; not elementary."))
rev.append(R(
    claim_id="C46", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.95, severity="critical",
    category="Sign/Arithmetic error",
    defect_location="Cor 4.12, 'In particular' line (l. 307)",
    exact_quote="In particular for l = 1; k = −1, x + P(y − x) = z + w + zw (x ≠ y) is P.R.",
    evidence=("$z\\odot_{1,-1}w = zw-z-w+2\\neq z+w+zw$. Script: `C46 residual odot_{1,-1}-(z+w+zw) = -2*w - 2*z + 2  at z=w=0: 2 vs 0`. "
              "$z+w+zw$ is $\\odot_{1,1}$ (k=+1), which is the abstract's headline equation; so the headline result is not the "
              "k=−1 case of Cor 4.12 as claimed, but the k=+1 case, which in addition has l=1 outside Thm 4.8 (see C44)."),
    counterexample="z=w=0: z ⊙_{1,-1} w = 2 while z+w+zw = 0",
    checks=["checks/C43_C46_specialisation.py"],
    passes={"restate": "z⊙_{1,−1}w = z+w+zw.", "attack": "Expansion refutes.", "proof_steps": "No proof; WRONG.",
            "hypothesis_ledger": "1 | −2 holds.", "cross_statement": "Same slip as C43."},
    prover_hint="refute", prover_note="z=w=0 gives 2 ≠ 0 by norm_num."))
rev.append(R(
    claim_id="C47", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85,
    evidence=("Additively PS subsets of ℤ have positive upper Banach density; Bergelson–Leibman (polynomials d and P(d), zero "
              "constant term, integer-valued) gives a and d≠0 with {a,a+d,a+P(d)}⊆A. For rational non-integer-valued P restrict "
              "d to Mℤ. Then x=a, y=a+d≠x, z=a+P(d) solve z=x+P(y−x). The statement omits d≠0, but the cited theorem supplies it."),
    passes={"restate": "∀ PS A⊆ℤ ∃ a, d≠0: a, a+d, a+P(d) ∈ A.", "attack": "Real-coefficient reading fails; rational reading OK.",
            "proof_steps": "Cited theorem; OK.", "hypothesis_ledger": "P(0)=0 essential.",
            "cross_statement": "Consistent with the class P of l. 214."},
    alternate_readings=["d=0 allowed: trivial.", "P real: false."],
    prover_hint="unclear", prover_note="Deep cited theorem (Bergelson–Leibman); not in Mathlib."))
rev.append(R(
    claim_id="C48", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.7,
    evidence=("P(z)=z^n with n≥1 has P(0)=0. x+(y−x)^n=z+w+zw is the k=+1 (not k=−1, see C46) instance; since "
              "z+w+zw=(z+1)(w+1)−1, shifting by 1 makes it X+(Y−X)^n=ZW, PR on ℕ by the cl K(βℕ,+)∩E(K(βℕ,·)) argument. "
              "The equation is true; its stated derivation inherits C46's wrong parameter and C44's l=1 gap."),
    passes={"restate": "∀ n∈ℕ, x+(y−x)^n=z+w+zw with x≠y is PR over ℤ.", "attack": "No counterexample; reduces to the ℕ result.",
            "proof_steps": "From C46 (WRONG specialisation); conclusion survives via k=1.",
            "hypothesis_ledger": "n≥1 needed for P(0)=0.", "cross_statement": "Depends on C46/C44 defects."},
    prover_hint="unclear", prover_note="Ultrafilter-level result; no finite route."))
rev.append(R(
    claim_id="C49", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.55,
    evidence=("Statement under-specified: ⊕_{l,k} is never defined (only ⊕_t and ⊙_{l,k}), l,k unquantified, x,y not listed "
              "variables, no x≠y side condition. Reading ⊕_{l,k} as ⊙_{l,k} (as in the typo in Cor 4.12's proof) with l|k−1, all "
              "variables equal to the identity e=(1−k)/l give a trivial monochromatic solution (x=y, P_i(0)=0, e⊙…⊙e=e), so the "
              "literal statement holds. With an intended x≠y the proof route (polynomial vdW for {a,a+d,a+P_i(d)} jointly; join "
              "via Thm 4.11) is valid for |l|≥2 and inherits C44's l=±1 defect. No specific defect beyond under-specification."),
    passes={"restate": "For l|k−1, P_i(0)=0: system x_i−P_i(y−x)=y_1⊙…⊙y_n (i≤m) PR.", "attack": "Trivial solution at identity.",
            "proof_steps": "PS ⇒ system with z_1: OK | central ⇒ z_2 product: OK | Thm 4.11: OK |l|≥2, WRONG l=±1",
            "hypothesis_ledger": "l,k hypothesis missing from statement.", "cross_statement": "⊕_{l,k} undefined; cf. ⊕_t (l. 137)."},
    alternate_readings=["⊕_{l,k}=⊙_{l,k}: true (trivially; nontrivially for |l|≥2).", "⊕ as an additive shift: trivially true."],
    prover_hint="unclear", prover_note="Under-specified; trivial witness at the identity under the ⊙ reading."))
for r in rev:
    q = r["exact_quote"]
    if q:
        assert q in P, (r["claim_id"], q)
json.dump({"reviews": rev}, open(os.path.join(AD, 'audit', 'adversary_a7.json'), 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)
print("ok", len(rev))
