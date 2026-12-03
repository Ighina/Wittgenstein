import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
paper = open(os.path.join(AUD, '..', 'paper.md'), encoding='utf-8').read()
Q54 = "one can easily deduce that every multiplicatively piecewise syndetic set contains A.P. of arbitrary length"
Q26 = "Theorem 4.2. For every t ∈ Z, ⊙t-piecewise syndetic sets contain A.P. of arbitrary length."
Q29 = "i.e., n ⊙t (a + P(d)) = c + P(d) ∈ A for some c ∈ Z"
Q34 = r"Hence for any $n \in \mathbb{Z}$, and if $l|(k-1)$ (where $l \neq 1$) we have $n \odot_{l,k} A = (kn + \frac{k^2 - k}{l}) + (ln+k) \cdot A$ is a syndetic/ piecewise syndetic set if $A$ is resp."
Q51 = r"If \( (S, +) \) is a commutative semigroup, then for every finite coloring of \( S \), there exists a monochromatic IP set."
for q in (Q54, Q26, Q29, Q34, Q51):
    assert q in paper, q
AB = ("Script output: `t absorbing for odot_t, {t} syndetic in (Z,odot_t), t in -6..6: OK` / "
      "`{t} contains a,a+d with d!=0?  False`.")
R = []
R.append(dict(claim_id="C25", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
  defect_location=None, exact_quote=None,
  evidence=("$h(x)=x+t$ is an isomorphism $(\\mathbb Z,\\cdot)\\to(\\mathbb Z,\\odot_t)$ ($h(xy)=xy+t=h(x)\\odot_t h(y)$), so $\\tilde h$ is an isomorphism of $\\beta\\mathbb Z$ and $\\tilde h(p)=p+t$ is a $\\odot_t$-idempotent containing $A+t$. "
    "Galvin-Glazer in $(\\mathbb Z,\\odot_t)$ gives $\\langle x_n\\rangle$ with all finite $\\odot_t$-products over distinct indices in $A+t$. "
    "Principal idempotents $\\delta_0,\\delta_1$: the constant sequences $x_n=t$ (absorbing) and $x_n=1+t$ (identity $h(1)$) work, since the statement asks for 'a sequence', not an injective one."),
  missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C26_absorbing.py"],
  passes=dict(restate="t in Z, p = p·p in βZ, A in p => exists <x_n> with σ_t(<x_n>) − t ⊆ A, σ_t = finite ⊙_t-products (l.265-267).",
    attack="Principal idempotents δ0, δ1 handled by constant sequences; nonprincipal by Galvin-Glazer transported by h.",
    proof_steps="h̃(p) idempotent OK; h(A)=A+t in h̃(p) OK; 'idempotent members contain σ_t of a sequence' OK (Galvin-Glazer, non-injective allowed).",
    hypothesis_ledger="idempotency of p used; t arbitrary.",
    cross_statement="l.73 claims idempotent members contain IP sets (injective, Def 2.1) — false for δ0, δ1, but Thm 4.1 does not require injectivity."),
  alternate_readings=["If σ_t (garbled reconstruction at l.265-267) allowed repeated indices it would be the generated ⊙_t-subsemigroup and the claim fails (t=0, A = squarefree integers > 1 lies in a multiplicative idempotent since it contains FP of distinct primes, yet x·x is not in A). Under the standard distinct-index reading the claim holds."],
  prover_hint="prove", prover_note="Transport Galvin-Glazer along h(x)=x+t; constant sequences for principal idempotents.", new_claim_suggested=None))
R.append(dict(claim_id="C54", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="critical", category="Counterexample",
  defect_location="l. 208, sentence before Theorem 4.2", exact_quote=Q54,
  evidence=("In $(\\mathbb Z,\\cdot)$ (the setting used in Thm 4.2's proof, $K(\\beta\\mathbb Z,\\cdot)$), $0$ is absorbing. By Def 2.3, $F=\\{0\\}$ gives $0^{-1}\\{0\\}=\\{y:0\\cdot y\\in\\{0\\}\\}=\\mathbb Z$, so $\\{0\\}$ is multiplicatively syndetic, hence piecewise syndetic "
    "(indeed $K(\\beta\\mathbb Z,\\cdot)=\\{\\delta_0\\}$). $\\{0\\}$ contains no A.P. $a,a+d$ with $d\\neq0$. (t = 0 case of the script) " + AB +
    " The vdW argument ('A.P.s invariant under multiplication') works in $(\\mathbb N,\\cdot)$ or $(\\mathbb Z^*,\\cdot)$, not on $\\mathbb Z$: the thick set may be witnessed only at $x=0$, and $0\\cdot\\{1,\\dots,N\\}=\\{0\\}$."),
  missing_hypothesis="work in (Z*,·) (exclude the absorbing element 0)", stated_elsewhere=None,
  counterexample="A = {0} ⊆ Z, syndetic in (Z,·) via F = {0}; no non-degenerate A.P.",
  checks=["checks/C26_absorbing.py"],
  passes=dict(restate="For all A ⊆ Z PS in (Z,·), for all l, exists a, d ≠ 0 with a+id in A for i ≤ l.", attack="A={0} is PS, contains no AP.",
    proof_steps="vdW + multiplicative invariance: WRONG on Z (dilation by 0 collapses).",
    hypothesis_ledger="Needs a semigroup without absorbing element (Z* or N); not stated.",
    cross_statement="Used verbatim in proof of Thm 4.2 (C26) with K(βZ,⊙t)."),
  alternate_readings=["d=0 allowed: trivially true (any nonempty set) — not the intended meaning.", "Over (N,·) or (Z*,·): true."],
  prover_hint="refute", prover_note="Witness A={0}, F={0}; no a, d≠0 with a, a+d in {0}.", new_claim_suggested=None))
R.append(dict(claim_id="C26", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="critical", category="Counterexample",
  defect_location="Theorem 4.2 (l. 210) and its proof (l. 212)", exact_quote=Q26,
  evidence=("$t\\odot_t b=tb-t(t+b)+t^2+t=t$ for all $b$: $t=h(0)$ is absorbing in $(\\mathbb Z,\\odot_t)$. So $A=\\{t\\}$ is $\\odot_t$-syndetic ($F=\\{t\\}$, $t^{-1}A=\\mathbb Z$), hence piecewise syndetic; indeed $K(\\beta\\mathbb Z,\\odot_t)=\\{\\delta_t\\}$ and a set is $\\odot_t$-PS iff it contains $t$. "
    "$\\{t\\}$ contains no A.P. with $d\\neq0$. " + AB +
    " The proof's step 'A − t multiplicatively PS ⇒ contains A.P.' rests on C54, which fails on $\\mathbb Z$ ($A-t=\\{0\\}$). Consequently '$\\bigcup_t cl(K(\\beta\\mathbb Z,\\odot_t))\\subseteq AP$' (l. 214) is also false: $\\{t\\}\\in\\delta_t$."),
  missing_hypothesis=None, stated_elsewhere=None,
  counterexample="any t, A = {t}: ⊙_t-syndetic via F = {t}; no a, d ≠ 0 with a, a+d in A",
  checks=["checks/C26_absorbing.py"],
  passes=dict(restate="For all t, A ⊆ Z ⊙_t-PS, all l: exists a, d≠0 with {a,…,a+ld} ⊆ A.", attack="Absorbing element t makes {t} syndetic.",
    proof_steps="A in p in K(βZ,⊙t) OK; A−t mult. PS OK; mult. PS ⇒ AP WRONG (C54); conclusion collapses.",
    hypothesis_ledger="Nothing excludes t; standing set-up is Z.",
    cross_statement="Same defect in Thm 4.8(2) for l=−1 (absorbing element k) and in the l.214 inclusion."),
  alternate_readings=["d=0 allowed: trivial.", "On Z\\{t} (transport of (Z*,·)): true."],
  prover_hint="refute", prover_note="t ⊙_t y = t by ring; {t} syndetic with F={t}; a = t = a+d forces d=0.", new_claim_suggested=None))
R.append(dict(claim_id="C27", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.72, severity=None, category=None,
  defect_location=None, exact_quote=None,
  evidence=("Reading $d\\neq0$ (otherwise $p(0)=0$ for all $p\\in\\mathcal P$ and $L=\\beta\\mathbb Z$ trivially). Nonemptiness: for finite $F\\subset\\mathcal P$, $q(n)=p(Dn)$ ($D$ clearing denominators) is an integer polynomial with $q(0)=0$, so polynomial vdW / [5] applies (e.g. minimal idempotents of $(\\beta\\mathbb Z,+)$). "
    "Left ideal: $A\\in p\\cdot q$ ⇒ pick $n\\neq0$ with $n^{-1}A\\in q$; with $F'=\\{f/n\\}$, $a+f(d)/n\\in n^{-1}A$ gives $na+f(d)\\in A$. $L\\subseteq\\beta\\mathbb Z\\setminus\\mathbb Z\\subseteq\\beta\\mathbb Z^*$ since principal $\\delta_x$ fail for $F=\\{x\\mapsto x\\}$ with $d\\ne0$."),
  missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
  passes=dict(restate="L ≠ ∅ and βZ*·L ⊆ L.", attack="d=0 literal reading trivialises L; non-integer p(d) handled by choosing d.",
    proof_steps="No proof given; standard argument above works.", hypothesis_ledger="Rational coefficients make F' ∈ P_f(P).",
    cross_statement="Same rescaling as Thm 4.3."),
  alternate_readings=["d=0 allowed: L = βZ, statement degenerate but not false in a load-bearing way."],
  prover_hint="unclear", prover_note="Ultrafilter statement resting on polynomial vdW [5]; informal only.", new_claim_suggested=None))
R.append(dict(claim_id="C28", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.78, severity=None, category=None,
  defect_location=None, exact_quote=None,
  evidence=("For $p\\in\\beta\\mathbb Z\\setminus\\mathbb Z$, $q\\in L$, $A\\in p\\odot_t q$: $\\{n:n^{-1}A\\in q\\}\\in p$ is infinite, so pick $n\\neq t$. $n\\odot_t x=t(t+1)-tn+(n-t)x$ (C19). With $F'=\\{f/(n-t)\\}$, $q\\in L$ gives $a+f(d)/(n-t)\\in n^{-1}A$, hence $c+f(d)\\in A$ with $c=t(t+1)-tn+(n-t)a$. "
    "Script: `n odot (a+P(d)) - (c + f(d))  = 0`. The theorem holds; the printed step is garbled (reported on C29). $(\\beta\\mathbb Z\\setminus\\mathbb Z,\\odot_t)$ is closed since $x\\mapsto n\\odot_t x$ is injective for $n\\ne t$."),
  missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C29_step.py"],
  passes=dict(restate="For all t, (βZ\\Z) ⊙_t L ⊆ L.", attack="n = t excluded by nonprincipality of p.",
    proof_steps="'⊆ p' typo for '∈ p'; choose n≠t OK; F' OK; displayed membership/identity garbled, corrected version OK.",
    hypothesis_ledger="p nonprincipal used to get n ≠ t.", cross_statement="Consistent with C19 and C27."),
  alternate_readings=[], prover_hint="unclear",
  prover_note="Ultrafilter result; reduces to the identity n⊙_t(a+f(d)/(n−t)) = c+f(d).", new_claim_suggested=None))
R.append(dict(claim_id="C29", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor", category="Algebraic manipulation",
  defect_location="proof of Theorem 4.3, display and following line (l. 222-224)", exact_quote=Q29,
  evidence=("With $P\\in F'$, $P=f/(n-t)$, $q\\in L$ gives $a+P(d)\\in n^{-1}A$, not $a+\\frac1n P(d)$; and $n\\odot_t(a+P(d))=c+(n-t)P(d)=c+f(d)$, not $c+P(d)$. Script output: "
    "`n odot (a+P(d)) - (c + P(d))  = (-n + t + 1)*f(d)/(-n + t)` (nonzero unless $n-t=1$); `n odot (a+P(d)/n) - (c+f(d))  = (1 - n)*f(d)/n`; corrected `n odot (a+P(d)) - (c + f(d))  = 0`. "
    "As printed the step yields the $F'$-pattern, not the $F$-pattern needed for $p\\odot_t q\\in L$. Also '$\\{n : n^{-1}A \\in q\\} \\subseteq p$' should be '$\\in p$'. The fix is immediate, so the theorem (C28) stands."),
  missing_hypothesis=None, stated_elsewhere=None,
  counterexample="n = t+2, P = f/2: n⊙_t(a+P(d)) = c + f(d) ≠ c + P(d) whenever f(d) ≠ 0",
  checks=["checks/C29_step.py"],
  passes=dict(restate="For P in F' = {f/(n−t)}: a+P(d) in n^{-1}A ⇒ n⊙_t(a+P(d)) = c+f(d) in A.", attack="Symbolic check of the printed identity.",
    proof_steps="display 'a+(1/n)P(d)' WRONG (spurious 1/n); 'n⊙t(a+P(d)) = c+P(d)' WRONG (should be c+f(d)); conclusion recoverable.",
    hypothesis_ledger="n ≠ t needed for F' to be defined.", cross_statement="C19 gives the correct factor n−t."),
  alternate_readings=["Reading P as the original f ∈ F and 1/n as 1/(n−t): correct."],
  prover_hint="prove", prover_note="Prove corrected identity n⊙_t(a+f(d)/(n−t)) = t(t+1)−tn+(n−t)a+f(d) by field_simp; ring.", new_claim_suggested=None))
R.append(dict(claim_id="C34", outcome="MISSING_HYPOTHESIS", error_detected=True, confidence=0.85, severity="minor", category="Missing hypothesis",
  defect_location="§4.2, l. 236 (feeds Theorem 4.8)", exact_quote=Q34,
  evidence=("The identity is correct: sympy `identity residual: 0`. But the conclusion 'syndetic/PS for any $n\\in\\mathbb Z$' needs $ln+k\\neq0$. Since $ln+k\\equiv k\\equiv1\\pmod l$, $ln+k=0$ forces $|l|=1$; $l=1$ is excluded but $l=-1$ satisfies $l\\mid(k-1)$, $l\\neq1$. "
    "Then $n=k$ gives $n\\odot_{-1,k}A=\\{k\\}$: script `l=-1,k=2, n=k: n odot A = {2}` (also k=3, -4, 7) and `l values = [-1]` (the only failing $l$). $\\{k\\}$ is not syndetic in $(\\mathbb Z,+)$. The same absorbing element $k$ refutes Thm 4.8(1),(2) for $l=-1$."),
  missing_hypothesis="l ≠ −1 (equivalently |l| ≠ 1, i.e. ln+k ≠ 0 for all n)", stated_elsewhere=None,
  counterexample="l = −1, k = 2, n = 2: n ⊙_{l,k} A = {2} for every nonempty A",
  checks=["checks/C34_identity.py"],
  passes=dict(restate="n⊙_{l,k}x = (kn+(k²−k)/l)+(ln+k)x; hence n⊙A syndetic/PS when A is, for all n.", attack="l=−1, n=k kills the dilation factor.",
    proof_steps="identity OK; 'n·A large for n in Z*' OK; applied with factor ln+k which can be 0: WRONG for l=−1.",
    hypothesis_ledger="l ≠ 1 stated; l ≠ −1 needed, not stated.", cross_statement="Thm 4.8 (parts 1, 2) inherits this case."),
  alternate_readings=["If l is tacitly positive the claim holds; §4.2 and Thm 4.8 take l, k ∈ Z."],
  prover_hint="refute", prover_note="Identity part by ring; largeness part refuted by l=−1, k=2, n=2 (image {2}).",
  new_claim_suggested="l.236 / Thm 4.8(1): for l | (k−1), l ≠ 1, all n: A syndetic in (Z,+) ⇒ n⊙_{l,k}A syndetic — false at l=−1, n=k"))
R.append(dict(claim_id="C51", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.85, severity="minor", category="Counterexample",
  defect_location="Theorem 2.2 (l. 71) read with Definition 2.1 (injective sequences)", exact_quote=Q51,
  evidence=("Def 2.1 requires an injective sequence. (i) Finite $S$, e.g. $\\{0\\}$: no injective sequence exists, so no IP set. (ii) Infinite: null semigroup $x+y=0$ on $\\mathbb N_0$, colour $0$ red and the rest blue; FS of any injective sequence contains its terms and $0$. Script: `FS prefix: [0, 3, 5, 7, 11] colours: {'red', 'blue'}`. "
    "Hindman's theorem for general commutative semigroups yields FS of a (not necessarily injective) sequence. Harmless for $(\\mathbb Z,+)$ and $(\\mathbb Z^*,\\cdot)$ where the paper uses it."),
  missing_hypothesis=None, stated_elsewhere=None, counterexample="S = {0}; or the null semigroup on N0 coloured {0} | N",
  checks=["checks/C51_null_semigroup.py"],
  passes=dict(restate="For all commutative S and finite colourings, exists injective <x_n> with FS monochromatic.", attack="finite and null semigroups.",
    proof_steps="cited, no proof", hypothesis_ledger="needs e.g. S infinite and cancellative, or drop injectivity.",
    cross_statement="Same injectivity issue at l.73 ('every idempotent member contains an IP set' fails for principal idempotents)."),
  alternate_readings=["Without the injectivity clause of Def 2.1: true (Hindman)."],
  prover_hint="refute", prover_note="S = Unit: no injective ℕ → S, hence no IP set.", new_claim_suggested=None))
json.dump({"reviews": R}, open(os.path.join(AUD, 'audit', 'adversary_a4.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("written", len(R))
