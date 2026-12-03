import json, io, os
here = os.path.dirname(os.path.abspath(__file__))
audit = os.path.dirname(here)
paper = io.open(os.path.join(os.path.dirname(audit), 'paper.md'), encoding='utf-8').read()


def R(cid, outcome, err, conf, sev, cat, loc, quote, ev, checks, passes, hint, note, cx=None):
    if quote is not None:
        assert quote in paper, quote
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev,
                category=cat, defect_location=loc, exact_quote=quote, evidence=ev,
                missing_hypothesis=None, stated_elsewhere=None, counterexample=cx, checks=checks,
                passes=passes, alternate_readings=[], prover_hint=hint, prover_note=note,
                new_claim_suggested=None)


CX = ("$k=\\mathbb R$, $K=\\mathbb C$, $\\phi(x)=\\dfrac{1+\\bar c x^3}{x^2(x^3-c)}$, $c=2+i$, degree 5. "
      "$\\phi(\\zeta_3x)=\\zeta_3\\phi(x)$; $\\mathcal A_\\phi=\\mu_3$ exactly (numeric search over fixed-point "
      "triples, |A|=3); $h(x)=-1/\\bar x\\in\\mathcal N_\\phi$ swaps $0,\\infty$; induced real structure on "
      "$u=x^3$ is $u\\mapsto -1/\\bar u$, so $P^D_\\xi(\\mathbb R)=\\emptyset$. Normal form $n=3$, $a=-2$, "
      "$\\deg q_1=\\deg q_2=1$: $2a+n\\deg q_1-n\\deg q_2=-4\\neq0$.")

C13_EV = (
    "The invariant preserved by an element $h\\in\\mathcal N_\\phi$ swapping $0$ and $\\infty$ is not the order "
    "of vanishing of $\\phi$ as a function. From $h\\phi=\\phi h$ with $h$ exchanging $0,\\infty$ on source and "
    "target, $\\mathrm{ord}_\\infty(\\phi)=\\mathrm{ord}_0(h^{-1}\\phi h)=-\\mathrm{ord}_0(\\phi)$; equivalently the "
    "local exponents agree, $a=a+n(\\deg q_1-\\deg q_2)$, i.e. $\\deg q_1=\\deg q_2$. The paper's relation "
    "$\\mathrm{ord}_0=\\mathrm{ord}_\\infty$ (i.e. $a=-(a+n\\deg q_1-n\\deg q_2)$) has the wrong sign: when "
    "$\\mathrm{ord}_0=\\mathrm{ord}_\\infty=a\\neq0$, $\\phi$ fixes one of $0,\\infty$ and sends the other to it, so "
    "they can NOT be swapped. Since $a\\equiv1\\pmod n$ with $n\\ge2$ forces $a\\neq0$, the correct relation and the "
    "paper's are incompatible.\n\nExplicit counterexample satisfying every hypothesis in force ($k=\\mathbb R$ "
    "perfect and infinite, $\\mathcal A$ non-trivial, $P^D_\\xi(k_\\xi)=\\emptyset$): " + CX +
    "\n\nScript output:\n```\nphi(z x) = z phi(x): True\nh o phi = phi o h  (h(x)=-1/conj x): True\n"
    "ord_0(phi) = -2  ord_inf(phi) = 2\npaper's quantity 2a + n d1 - n d2 = -4\n"
    "local exponent at 0: a = -2 ; local exponent at inf: a + n(d1-d2) = -2\n"
    "|A_phi| = 3   (C38 script; the only antiholomorphic involution commuting with phi is x->-1/conj x: "
    "NO real points)\n```\nHere ord$_0\\ne$ ord$_\\infty$ yet $\\{0\\}$ is not distinguished ($h$ maps 0 to "
    "$\\infty$), and $2a+n\\deg q_1-n\\deg q_2\\neq0$. The downstream conclusion $n=2$ (C14) fails ($n=3$). The "
    "same example (odd degree 5, $\\mathcal A=\\mu_3$, no descent to $\\mathbb P^1_{\\mathbb R}$ by Corollary 6) "
    "also refutes Theorem 2/3's first bullet.")

reviews = [
    R("C09", "NO_DEFECT_FOUND", False, 0.6, None, None, None, None,
      "Cited result [Bre24, Prop. 28]; its statement is not in the manuscript so it cannot be checked word by "
      "word. Consistent with every instance examined: in the explicit degree-5 example of C13 "
      "($P^D_\\xi(\\mathbb R)=\\emptyset$) the stabiliser is $\\mu_3$, cyclic of order prime to char 0. Note: the "
      "case $\\mathcal A$ non-trivial with $P^D(k_\\xi)=\\emptyset$ is NOT empty (that example), so the subsequent "
      "proof must handle cyclic groups of order $\\ge3$.",
      ["checks/C38_cyclic3_counterexample.py"],
      {"restate": "If P^D_ξ(k_ξ)=∅ then 𝒜_φ is cyclic of order prime to char k.",
       "attack": "μ3 example (P^D(R)=∅): A=μ3 cyclic, consistent.",
       "proof_steps": "citation only: GAP (unverifiable from manuscript)",
       "hypothesis_ledger": "uses P^D(k_ξ)=∅ and finiteness of 𝒜 (l.95)",
       "cross_statement": "consistent with C08 / Corollary 6"},
      "unclear", "Citation to Bre24 Prop. 28; not formalisable; treat as an axiom."),
    R("C10", "NO_DEFECT_FOUND", False, 0.85, None, None, None, None,
      "A cyclic group of order $n$ prime to $p$ in PGL$_2(K)$ is diagonalisable with two fixed points; in those "
      "coordinates it is $x\\mapsto\\zeta_n x$. $\\phi(\\zeta x)=\\zeta\\phi(x)$ makes $\\phi(x)/x$ invariant under "
      "$x\\mapsto\\zeta x$, hence $\\phi(x)/x=R(x^n)$. Write $R(y)=\\mu y^m P(y)/Q(y)$ and $P(x^n)=\\pm\\prod_i "
      "q_1(\\zeta^i x)$ with $q_1(x)=\\prod_j(x-\\beta_j)$, $\\beta_j^n$ the roots of $P$ (uses "
      "$\\prod_i(\\zeta^ix-\\beta)=\\pm(x^n-\\beta^n)$). So the form holds with $a=1+nm$, $q_i(0)\\neq0$ and the "
      "fraction reduced. Verified on the C13 example ($a=-2$).",
      ["checks/C13_vanishing_orders.py"],
      {"restate": "x↦ζ_n x stabilises φ ⇒ φ = λ x^a ∏ q1(ζ^i x)/q2(ζ^i x).",
       "attack": "n=1 trivial; example n=3 fits with a=-2.",
       "proof_steps": "diagonalisation OK; invariance ⇒ R(x^n) OK; factorisation OK",
       "hypothesis_ledger": "n prime to char needed for ζ_n and diagonalisability (C09)",
       "cross_statement": "normalisation q_i(0)≠0 implicit, needed by C13/C15; achievable"},
      "prove", "φ(x)/x is μ_n-invariant hence a rational function of x^n; factor over K."),
    R("C11", "NO_DEFECT_FOUND", False, 0.92, None, None, None, None,
      "$\\phi^f=\\phi$ with $f(x)=\\zeta x$ gives $\\phi(\\zeta x)=\\zeta\\phi(x)$. Substituting: "
      "$\\phi(\\zeta x)=\\lambda\\zeta^a x^a\\prod_i q_1(\\zeta^{i+1}x)/q_2(\\zeta^{i+1}x)=\\zeta^a\\phi(x)$ (reindex "
      "mod $n$), so $\\zeta^a=\\zeta$ since $\\phi\\neq0$. Checked symbolically on the C13 example "
      "($\\zeta_3^{-2}=\\zeta_3$).",
      ["checks/C13_vanishing_orders.py"],
      {"restate": "φ(ζx)=ζφ(x) and the normal form give ζ^a=ζ.", "attack": "example n=3, a=-2 OK",
       "proof_steps": "reindexing OK; cancel φ≠0 OK", "hypothesis_ledger": "none beyond C10",
       "cross_statement": "OK"},
      "prove", "Product over a full μ_n-orbit is invariant; compare factors."),
    R("C12", "NO_DEFECT_FOUND", False, 0.97, None, None, None, None,
      "$\\zeta^{a-1}=1$ and ord$(\\zeta)=n$ give $n\\mid a-1$. Exhaustive check $n\\le29$, $|a|\\le60$: "
      "`C12 violations: []`.",
      ["checks/C12_C14_arith.py"],
      {"restate": "ζ primitive n-th root, ζ^a=ζ ⇒ a≡1 mod n.", "attack": "exhaustive small cases: none",
       "proof_steps": "OK", "hypothesis_ledger": "n≥1", "cross_statement": "OK"},
      "prove", "IsPrimitiveRoot.zpow_eq_one_iff_dvd applied to a-1."),
    R("C13", "COUNTEREXAMPLE", True, 0.9, "critical", "Counterexample",
      "Proof of Theorem 2, l. 147-155: the identity 2a + n deg q1 - n deg q2 = 0 and its justification "
      "(l. 155, 'orders of vanishing different => {0} distinguished')",
      "If the orders of vanishing of \\( \\phi \\) on \\( 0 \\) and \\( \\infty \\) are different, then "
      "\\( \\{0\\} \\) is a distinguished subset as well",
      C13_EV,
      ["checks/C13_vanishing_orders.py", "checks/C38_cyclic3_counterexample.py"],
      {"restate": "Under P^D(k_ξ)=∅ (and q_i(0)≠0), ord_0 φ = ord_∞ φ, i.e. 2a+n d1−n d2=0.",
       "attack": "μ3 example with semilinear swap h(x)=−1/x̄: P^D(R)=∅, 2a+n d1−n d2=−4.",
       "proof_steps": "l.153 equivalence (ord_0=a, ord_∞=−(a+n(d1−d2))): OK; {0,∞} distinguished: OK; "
                      "'orders differ ⇒ {0} distinguished': WRONG (𝒩_φ preserves fixedness and local "
                      "exponent, forcing a = a+n(d1−d2), not ord equality)",
       "hypothesis_ledger": "P^D(k_ξ)=∅ only used for 'absurd'; the faulty implication is independent of it",
       "cross_statement": "With C12 (a≡1 mod n, n≥2, so a≠0) the correct invariant d1=d2 contradicts the "
                          "paper's equation; C14's n=2 rests on the wrong equation"},
      "refute", "Witness φ=(1+(2−i)x³)/(x²(x³−(2+i))) over R: A=μ3, P^D(R)=∅, 2a+3d1−3d2=−4.", cx=CX),
    R("C14", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
      "As a pure arithmetic implication it is correct: $a\\equiv1$, $2a\\equiv0\\pmod n$ ⇒ $n\\mid2$ ⇒ $n=2$ "
      "(n≠1), then $a=d_2-d_1$. Exhaustive check ($n<40$, $|a|\\le80$, $d_i<15$): only $n=2$ reached, no "
      "violations. BUT its premise $2a+n\\deg q_1-n\\deg q_2=0$ comes from C13, which is false (μ3 "
      "counterexample, n=3); the conclusion $n=2$ therefore does not hold in the proof's context. Defect "
      "routed to C13.",
      ["checks/C12_C14_arith.py"],
      {"restate": "n≠1, a≡1 (n), 2a+n d1−n d2=0 ⇒ n=2, a=d2−d1.", "attack": "exhaustive search: none",
       "proof_steps": "OK", "hypothesis_ledger": "n≠1 used",
       "cross_statement": "premise from C13 is false in the C13 counterexample"},
      "prove", "From a≡1 and 2a≡0 mod n get n|2; omega / Int.emod arithmetic."),
    R("C15", "NO_DEFECT_FOUND", False, 0.88, None, None, None, None,
      "With $q_i(0)\\neq0$ and $q_1(x)q_1(-x)/(q_2(x)q_2(-x))$ reduced (normal form of C10): if $d_2\\ge d_1$ "
      "numerator degree $d_1+d_2$, denominator $2d_2$; else numerator $2d_1$, denominator $d_1+d_2$; max "
      "$=2\\max(d_1,d_2)$. Random sympy test over 284 reduced instances: `mismatches 0`. Only reached via the "
      "faulty C13.",
      ["checks/C15_degree.py"],
      {"restate": "deg(λ x^{d2−d1} q1(x)q1(−x)/(q2(x)q2(−x))) = 2max(d1,d2).",
       "attack": "random reduced instances incl. d1=d2: all OK",
       "proof_steps": "OK given reduced fraction and q_i(0)≠0",
       "hypothesis_ledger": "reduced fraction / q_i(0)≠0 implicit (assumptions.md)",
       "cross_statement": "depends on C14 whose premise fails"},
      "prove", "Compare numerator and denominator degrees; no cancellation by reducedness."),
    R("C16", "NO_DEFECT_FOUND", False, 0.8, None, None, None, None,
      "In the n=2 branch $|\\mathcal A_\\xi|=2$ is prime to char k by C09, so Theorem 1's hypothesis "
      "char k ∤ |𝔄_ξ| holds; even degree (C15) gives descent to $\\mathbb P^1_{k_\\xi}$, contradicting "
      "$P^D(k_\\xi)=\\emptyset$ via Corollary 6. The application is correct; the branch is reached only through "
      "the faulty C13.",
      [],
      {"restate": "Theorem 1 applies: deg even and char∤2.", "attack": "char 2 excluded by C09",
       "proof_steps": "OK", "hypothesis_ledger": "char k ∤ |𝔄_ξ| from C09; perfect base field standing",
       "cross_statement": "conditional on C13/C14"},
      "unclear", "Citation of Silverman's Theorem 5.1; not formalisable."),
]
json.dump({"reviews": reviews}, io.open(os.path.join(audit, 'audit', 'adversary_B.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("ok", len(reviews))
