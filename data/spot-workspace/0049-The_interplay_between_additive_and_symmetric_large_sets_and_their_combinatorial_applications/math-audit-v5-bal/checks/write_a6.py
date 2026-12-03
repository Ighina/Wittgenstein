import json, io, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = io.open(os.path.join(os.path.dirname(AUD), "paper.md"), encoding="utf8").read()
CHK = ["checks/C35_C40_odot_lk.py"]
out_ck = ("l values with some n: l*n+k == 0 : [-1]\n"
          "l=-1: k is absorbing for k in -5..5\n"
          "l=-1,k=0: 0 (.) Z-window = [0]\n"
          "C38: y in D with 0(.)y in D (should be empty): []\n"
          "identity n(.)x = kn+(k^2-k)/l + (ln+k)x verified on samples")
base_ledger = ("Hypotheses: l != 1, l | k-1 (hence l != 0, k = 1 mod l, gcd(l,k)=1). l = -1 is allowed: -1 | k-1 for every k. "
               "The proof (l.236, 'n·A is syndetic/PS for all n in Z*') needs the multiplier ln+k to be non-zero, which is never stated; "
               "ln+k = 0 has an integer solution (n = k) exactly when l = -1 (|l|>=2 with gcd(l,k)=1 excludes it).")
R = []


def rev(**kw):
    d = dict(claim_id=None, outcome=None, error_detected=False, confidence=0.0, severity=None,
             category=None, defect_location=None, exact_quote=None, evidence="",
             missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=CHK,
             passes={}, alternate_readings=[], prover_hint="unclear", prover_note="",
             new_claim_suggested=None)
    d.update(kw)
    if d["exact_quote"] is not None:
        assert d["exact_quote"] in paper, d["claim_id"]
    R.append(d)


rev(claim_id="C35", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="minor",
    category="Counterexample",
    defect_location="Thm 4.8 (1), l. 271; justification l. 236",
    exact_quote="1. If A is piecewise syndetic/syndetic in (ℤ,+), then n ⊙_{l,k} A is piecewise syndetic/syndetic in (ℤ,+).",
    evidence=("By C34, $n\\odot_{l,k}A = (kn+\\frac{k^2-k}{l}) + (ln+k)A$. Take $l=-1$ (allowed: $l\\ne1$, $-1\\mid k-1$), $k=0$, so $a\\odot b=-ab$, and $n=0$: "
              "$0\\odot\\mathbb Z=\\{0\\}$, while $\\mathbb Z$ is additively syndetic and $\\{0\\}$ is not. In general for $l=-1$, $n=k$ is absorbing: $k\\odot A=\\{k\\}$ for every nonempty $A$. "
              "For $|l|\\ge2$ the multiplier $ln+k$ never vanishes (gcd$(l,k)=1$) and the claim is true (gaps of $c+mA$ are at most $|m|$ times the gaps of $A$).\n\nScript output:\n```\n" + out_ck + "\n```"),
    missing_hypothesis="l ≠ −1 (equivalently ln + k ≠ 0, i.e. n ≠ −k/l)",
    counterexample="l = −1, k = 0, n = 0, A = ℤ: 0 ⊙_{−1,0} ℤ = {0}, not additively syndetic",
    passes={"restate": "∀ l≠1, k, l|k−1, ∀ n, ∀ A ⊆ ℤ additively syndetic: n⊙_{l,k}A additively syndetic.",
            "attack": "Boundary l = −1: k is a zero of ⊙_{−1,k}; n = k collapses A to a point. Fails.",
            "proof_steps": "l.236 'n·A syndetic for n∈Z*' OK; applied with multiplier ln+k: WRONG when ln+k=0 (l=−1, n=k). Translation step OK.",
            "hypothesis_ledger": base_ledger,
            "cross_statement": "Thms 3.3/4.3 restrict to βℤ* / βℤ∖ℤ to avoid the absorbing element t; Thm 4.8 excludes l=1 but not l=−1. l.133 asserts (ℤ,⊙_{l,k}) is a group, false for l=−1 (isomorphic to (ℤ,·) via x↦k−x)."},
    alternate_readings=["If l = −1 is (implicitly) excluded, or n ≠ −k/l, the claim holds."],
    prover_hint="refute",
    prover_note="Refute at l=−1,k=0,n=0,A=univ: image is {0}; {0} not syndetic (for finite F take y = 1 + max|F|).")

rev(claim_id="C36", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="minor",
    category="Counterexample",
    defect_location="Thm 4.8 (1), l. 271; justification l. 236",
    exact_quote="1. If A is piecewise syndetic/syndetic in (ℤ,+), then n ⊙_{l,k} A is piecewise syndetic/syndetic in (ℤ,+).",
    evidence=("Same witness as C35: $l=-1,k=0,n=0$, $A=\\mathbb Z$ (additively PS), $0\\odot_{-1,0}A=\\{0\\}$; a singleton is not additively PS "
              "(a finite union of translates of $\\{0\\}$ is finite, hence not thick). For $|l|\\ge2$, $m=ln+k\\ne0$ and $c+mA$ is PS: if $\\bigcup_{x\\in F}(A-x)$ is thick then "
              "$\\bigcup_{x\\in F,0\\le r<|m|}(mA-mx-r)$ contains long intervals.\n\nScript output:\n```\n" + out_ck + "\n```"),
    missing_hypothesis="l ≠ −1 (equivalently ln + k ≠ 0)",
    counterexample="l = −1, k = 0, n = 0, A = ℤ: 0 ⊙ ℤ = {0}, not additively piecewise syndetic",
    passes={"restate": "∀ l≠1, k, l|k−1, ∀ n, A additively PS ⇒ n⊙_{l,k}A additively PS.",
            "attack": "l=−1, n=k: image is {k}. Fails.",
            "proof_steps": "Multiplication by a nonzero integer preserves PS: OK; nonzero-ness of ln+k: WRONG at l=−1, n=k.",
            "hypothesis_ledger": base_ledger,
            "cross_statement": "As C35."},
    alternate_readings=["With l ∉ {±1} the claim is true."],
    prover_hint="refute",
    prover_note="Refute at l=−1,k=0,n=0,A=univ; {0} not PS: for finite F, {y | ∃x∈F, x+y=0} is finite, not thick.")

rev(claim_id="C37", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="minor",
    category="Counterexample",
    defect_location="Thm 4.8 (1)(a), l. 272",
    exact_quote="(a) cl(K(βℤ,+)) is a left ideal in (βℤ, ⊙_{l,k})",
    evidence=("For $l=-1$ and any $k$, $k\\odot y=k$ for all $y$ (script). With $p=e_k$ (principal) and any $q\\in cl(K(\\beta\\mathbb Z,+))$: "
              "$A\\in e_k\\odot q\\iff k^{-1}A\\in q$, and $k^{-1}A\\in\\{\\emptyset,\\mathbb Z\\}$ according as $k\\in A$; so $e_k\\odot q=e_k$. "
              "But $cl(K(\\beta\\mathbb Z,+))\\subseteq\\beta\\mathbb Z\\setminus\\mathbb Z$ (closed, contains K), so $e_k\\notin cl(K)$. "
              "Hence $\\beta\\mathbb Z\\odot cl(K)\\not\\subseteq cl(K)$. Thm 3.3 avoided the zero by working in $\\beta\\mathbb Z^*$; Thm 4.8 uses all of $\\beta\\mathbb Z$. "
              "For $|l|\\ge2$ the argument goes through.\n\nScript output:\n```\n" + out_ck + "\n```"),
    missing_hypothesis="l ≠ −1, or restrict the left factor to βℤ ∖ {e_k} (as Thm 3.3 does with βℤ*)",
    counterexample="l = −1, any k, p = principal ultrafilter at k, q ∈ cl(K(βℤ,+)): p ⊙ q = e_k ∉ cl(K(βℤ,+))",
    passes={"restate": "∀ p ∈ βℤ, q ∈ cl K(βℤ,+): p ⊙_{l,k} q ∈ cl K(βℤ,+).",
            "attack": "Principal p at the absorbing element (l=−1). Fails.",
            "proof_steps": "A∈p⊙q ⇒ {n: n^{-1}A∈q}∈p OK; pick n, n^{-1}A PS OK; n⊙(n^{-1}A) ⊆ A PS: WRONG when n=k, l=−1 (depends on C36).",
            "hypothesis_ledger": base_ledger,
            "cross_statement": "Depends on C36, which fails at the same instance. Thm 3.3 states the t-version only for βℤ*."},
    alternate_readings=["If βℤ is read as βℤ∖ℤ or βℤ* (as in Thms 3.3, 4.3), the failure disappears and the claim holds."],
    prover_hint="refute",
    prover_note="Informal: e_k is a left zero for l=−1; e_k ∉ βℤ∖ℤ ⊇ cl K(βℤ,+).")

rev(claim_id="C38", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.92, severity="critical",
    category="Counterexample",
    defect_location="Thm 4.8 (1)(b), l. 273; proof l. 280 ('similar to ... 3.5')",
    exact_quote="(b) if A is a syndetic set in (ℤ, ⊙_{l,k}), then A is syndetic in (ℤ,+).",
    evidence=("False for every admissible $l$, not only $l=-1$.\n\n"
              "(i) $l=-1$: $A=\\{k\\}$ is $\\odot$-syndetic with $F=\\{k\\}$ ($k\\odot y=k\\in A$ for all $y$) but not additively syndetic.\n\n"
              "(ii) $l=2,k=3$ ($2\\mid2$): $(-1)\\odot y=y$, $0\\odot y=3y+3$. Let $D=\\bigcup_{j\\ge1}[a_j,a_j+j]$, $a_j=10^{j+2}$, $A=\\mathbb Z\\setminus D$. "
              "For $y\\notin D$, $(-1)\\odot y=y\\in A$; for $y\\in[a_j,a_j+j]$, $0\\odot y\\in[3a_j+3,3a_j+3j+3]\\subset(a_j+j,a_{j+1})$, so $0\\odot y\\in A$. "
              "Thus $\\mathbb Z=(-1)^{-1}A\\cup0^{-1}A$: $A$ is $\\odot_{2,3}$-syndetic; but $A$ misses intervals of every length, so it is not additively syndetic. Script: no $y\\in D$ with $0\\odot y\\in D$ for $j\\le9$.\n\n"
              "The cited proof (Thm 3.5) only yields additively *piecewise* syndetic (one of finitely many $t_i^{-1}A$ covering $\\mathbb Z$ is central, not syndetic), and the paper itself calls 3.5 the 'weaker result'. The conclusion of (b) should read 'piecewise syndetic'.\n\nScript output:\n```\n" + out_ck + "\n```"),
    counterexample="l=2, k=3, A = ℤ ∖ ⋃_{j≥1}[10^{j+2}, 10^{j+2}+j], witness F = {−1, 0}. Also l=−1, A={k}.",
    passes={"restate": "∀ l≠1, k, l|k−1, A ⊆ ℤ: (∃ finite F, ∀y ∃x∈F, x⊙y∈A) ⇒ A additively syndetic.",
            "attack": "Via x↦lx+k, (ℤ,⊙)≅(1+lℤ,·). Complement additively thick but not multiplicatively thick ⇒ counterexample; constructed explicitly.",
            "proof_steps": "'similar to Thm 3.5': 3.5's argument gives some s^{-1}A central ⇒ A ⊇ affine image of it, PS only. Upgrade to syndetic: WRONG (no argument; false).",
            "hypothesis_ledger": "No extra hypothesis rescues it; fails for |l|≥2 as well.",
            "cross_statement": "Inconsistent with the paper's own Thm 3.5 (C22), presented as the weaker (PS) conclusion for ⊙_t; 'Hence' suggests (b) follows from (1), but (1) is additive→additive and cannot yield it."},
    alternate_readings=["If the conclusion is read as 'piecewise syndetic in (ℤ,+)', the claim is true for |l|≥2 (still false for l=−1 via A={k})."],
    prover_hint="refute",
    prover_note="Easiest Lean witness: l=−1, k=0 (a⊙b=−ab), A={0}, F={0}; {0} not additively syndetic.")

rev(claim_id="C39", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="minor",
    category="Counterexample",
    defect_location="Thm 4.8 (2), l. 275; proof l. 282",
    exact_quote="2. Every ⊙_{l,k}-piecewise syndetic set contains A.P. of arbitrary length.",
    evidence=("$l=-1$, any $k$: $A=\\{k\\}$ is $\\odot$-PS by Def 2.3 with $F=\\{k\\}$, since $k^{-1}A=\\{y:k\\odot y=k\\}=\\mathbb Z$ is thick. $A$ contains no non-degenerate 2-term A.P. "
              "Equivalently $K(\\beta\\mathbb Z,\\odot_{-1,k})=\\{e_k\\}$. The proof step 'for each $n\\in\\mathbb Z$, $n\\odot_{l,k}p\\in AP$' fails at $n=k$: $k\\odot p=e_k\\notin AP$. "
              "For $|l|\\ge2$ the claim is true: $(\\mathbb Z,\\odot)\\cong(1+l\\mathbb Z,\\cdot)$ affinely, which has no zero; a thick set there contains $y\\{1,1+l,\\dots,1+Nl\\}$, an A.P.; van der Waerden on the finite cover by the $x^{-1}A$ and multiplication by $x\\ne0$ give A.P.s in $A$.\n\nScript output:\n```\n" + out_ck + "\n```"),
    missing_hypothesis="l ≠ −1 (no absorbing element)",
    counterexample="l = −1, k = 0, A = {0}: ⊙-PS (0^{-1}{0} = ℤ thick), contains no A.P. {a, a+d}, d ≠ 0",
    passes={"restate": "∀ l≠1, k, l|k−1, A ⊙-PS ⇒ ∀m ∃a, d≠0, {a,…,a+md} ⊆ A.",
            "attack": "Absorbing element at l=−1 makes singletons PS. Fails.",
            "proof_steps": "n⊙p ∈ AP for all n: WRONG at n=k, l=−1; closure step OK; AP⊙βℤ ⊆ AP: GAP ('easy to verify'), fine for |l|≥2; K ⊆ two-sided ideal: OK.",
            "hypothesis_ledger": base_ledger,
            "cross_statement": "Same defect afflicts Thm 4.2 (t-version, absorbing element t), outside this batch."},
    alternate_readings=["If A.P.s may be degenerate (d=0), the claim is trivially true for nonempty A; the non-degenerate reading (notation.md) fails at l=−1."],
    prover_hint="refute",
    prover_note="Refute at l=−1,k=0,A={0}: PS via F={0}; a, a+d ∈ {0} forces d=0.")

rev(claim_id="C40", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85, severity="minor",
    category="Counterexample",
    defect_location="Thm 4.8 (3), l. 277; proof l. 284 ('similar to ... 4.3')",
    exact_quote="3. L is a left ideal in (βℤ, ⊙_{l,k}).",
    evidence=("$l=-1$: for $q\\in L$ ($L\\neq\\emptyset$ by [5]) and $p=e_k$, $e_k\\odot q=e_k$ (as in C37). $e_k\\notin L$ under the non-degenerate reading: with $A=\\{k\\}$ and $F=\\{x,2x\\}$, $a+d=a+2d=k$ forces $d=0$. "
              "Thm 4.3 states the $t$-version only for $\\beta\\mathbb Z\\setminus\\mathbb Z$ and picks $n\\ne t$ to avoid the zero; Thm 4.8(3) claims all of $\\beta\\mathbb Z$, where principal $p$ forces $n=k$. "
              "For $|l|\\ge2$: $n\\odot x=c+mx$, $m\\neq0$; given $F$ use $F'=\\{x\\mapsto P(mx)/m\\}$ and $d'=md$, so the claim holds.\n\nScript output:\n```\n" + out_ck + "\n```"),
    missing_hypothesis="l ≠ −1, or left factor restricted to βℤ ∖ ℤ as in Thm 4.3",
    counterexample="l = −1, any k, p = e_k, q ∈ L: p ⊙ q = e_k ∉ L ({k} ∈ e_k contains no a+P(d), P ∈ {x,2x}, d≠0)",
    passes={"restate": "∀ p ∈ βℤ, q ∈ L: p ⊙_{l,k} q ∈ L, L = ultrafilters each member of which contains {a+P(d): P∈F} for every finite F ⊆ P (some a, d≠0).",
            "attack": "Principal p at the absorbing element k for l=−1. Fails.",
            "proof_steps": "Pick n with n^{-1}A ∈ q: OK; rescale polynomials by 1/(ln+k): WRONG when ln+k=0.",
            "hypothesis_ledger": base_ledger,
            "cross_statement": "C34 (affine form) correct; C28 (Thm 4.3) is the βℤ∖ℤ version; the generalisation silently enlarges the domain to βℤ."},
    alternate_readings=["Literal reading of L (d ∈ ℤ, d = 0 allowed) gives L = βℤ and the claim is trivially true; under the intended d ≠ 0 reading it fails at l = −1."],
    prover_hint="refute",
    prover_note="Informal: left zero e_k for l=−1 is not in L (non-degenerate reading).")

json.dump({"reviews": R}, io.open(os.path.join(AUD, "audit", "adversary_a6.json"), "w", encoding="utf8"),
          ensure_ascii=False, indent=1)
print("ok", len(R))
