import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper = open('../paper.md', encoding='utf8').read()
CE = "k=1: 2.2034; k=4: 4.15888; k=10: 8.31777; k=15: 11.78350 -- equals (k+2)log 2 + o(1), unbounded"
R = []
R.append(dict(claim_id="C06", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.92, severity="critical",
 category="Counterexample", defect_location="Theorem 1.4, inequality (11) (l. 148); proof step l. 484 (C29)",
 exact_quote=r"(q-1) h(x) \leq \sum_{j=1}^{q} N(x, a_j) + O(1).",
 evidence=("Take $\\kappa=\\mathbb Q$, $S=\\{\\infty,2,3\\}$ (allowed: l. 13 only asks $S\\supseteq M_\\kappa^\\infty$ finite), $q=2$, $a_1=0,a_2=1$, "
  "$x=3^{2^k}$ (rational integers, infinitely many). For $p\\notin S$, $\\chi_p(x,a)=|x-a|_p$, so $N(x,0)=0$ and $N(x,1)=\\log\\big((x-1)/2^{v_2(x-1)}\\big)$ with $v_2(3^{2^k}-1)=k+2$. "
  "Hence $h(x)-N(x,0)-N(x,1)=\\log\\frac{\\sqrt{1+x^2}}{x-1}+(k+2)\\log2\\to\\infty$, so (11) fails for infinitely many $x$ whatever the $O(1)$. "
  "Script checks/C06_C07_counterexample.py: " + CE + ". The proof breaks at l. 484 (C29): $m(y,0)$ includes non-archimedean $w\\in S$ where $\\|y\\|_w$ is unbounded below. "
  "Secondary: l. 143 says Thm 1.4 proves Conjecture 1.2 for integers, but (11) uses non-truncated $N$, not $\\overline N$ as in (9)."),
 missing_hypothesis="S = M_kappa^infty (no finite places in S)", stated_elsewhere=None,
 counterexample="kappa=Q, S={inf,2,3}, q=2, a=(0,1), x=3^(2^k): h(x)-N(x,0)-N(x,1) = (k+2)log2 + o(1)",
 checks=["checks/C06_C07_counterexample.py", "checks/C29_my0.py"],
 passes=dict(restate="For number field kappa, finite S containing M_inf, distinct a_j in kappa-bar: exists C, for all but finitely many algebraic integers x in kappa, (q-1)h(x) <= sum_j N(x,a_j)+C.",
  attack="S with finite primes: 3^(2^k) family breaks it (verified). With S=M_inf and kappa=Q the claim is trivial (N(x,a)=log|x-a|).",
  proof_steps="Thm 2.1 (19) [x' depends on x despite 'there exist x' ... all but finitely many x' - GAP/quantifier]; C27 OK; C28 WRONG as stated (units), repairable by unit choice; C29 WRONG at non-arch w in S; conclusion (20) unsupported.",
  hypothesis_ledger="Proof uses, unstated, that S has no finite places (to get m(y,0)=O(1)). Standing assumption l.13/l.84 allows finite places.",
  cross_statement="(11) vs Conjecture 1.2 (9): different N (non-truncated); claim 'prove Conjecture 1.2 for algebraic integers' (l.143) is not what (11) says. (20) has N(x,inf), zero for integral x."),
 alternate_readings=["S = M_kappa^infty only: counterexample does not apply; over Q the claim is then trivial; not established in general by the paper (C28 needs unit renormalisation).",
                     "S arbitrary finite containing M_inf (the paper's literal set-up): false."],
 prover_hint="refute", prover_note="Instance kappa=Q, S={inf,2,3}, a=0,1, x=3^(2^k); key fact v_2(3^(2^k)-1)=k+2 (LTE), so the gap (k+2)log2 is unbounded.",
 new_claim_suggested=None))
R.append(dict(claim_id="C07", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.9, severity="critical",
 category="Counterexample", defect_location="Theorem 1.5, inequality (12) (l. 155); proof l. 492 (C30)",
 exact_quote=r"h(x) \leq N(x, \infty) + N(x, a_1) + N(x, a_2) + O(1).",
 evidence=("Rational integers are simple (no negative ideal exponents). Same family as C06: $\\kappa=\\mathbb Q$, $S=\\{\\infty,2,3\\}$, $a_1=0,a_2=1$, $x=3^{2^k}$. "
  "$N(x,\\infty)=0$ under both the literal l. 19 definition and (6), since $x$ is a $p$-unit for $p\\notin S$. Then $h(x)-N(x,\\infty)-N(x,0)-N(x,1)=(k+2)\\log 2+o(1)\\to\\infty$. "
  "Script checks/C06_C07_counterexample.py: " + CE + ". The proof's integrality step (C30) also fails for simple $x$ with a denominator at an $S$-prime (checks/C30_simple.py)."),
 missing_hypothesis="S = M_kappa^infty", stated_elsewhere=None,
 counterexample="kappa=Q, S={inf,2,3}, a=(0,1), x=3^(2^k) (integers, simple)",
 checks=["checks/C06_C07_counterexample.py", "checks/C30_simple.py"],
 passes=dict(restate="Distinct a1,a2 in kappa-bar: exists C with h(x) <= N(x,inf)+N(x,a1)+N(x,a2)+C for all but finitely many simple x in kappa.",
  attack="Integer subfamily reduces to C06 q=2 counterexample (verified).",
  proof_steps="C30 integrality WRONG when x has S-prime denominators; rest 'as Theorem 1.4' inherits C29 WRONG.",
  hypothesis_ledger="Uses S = M_inf implicitly (both in C29 and C30).",
  cross_statement="Theorem 1.6's proof (l. 498) applies (12) with truncated N-bar, but (12) is stated with non-truncated N; (21) does not follow from (12) as stated."),
 alternate_readings=["S = M_inf: counterexample not applicable; over Q with N non-truncated the integer case is trivial."],
 prover_hint="refute", prover_note="Same witness as C06 (x=3^(2^k), S={inf,2,3}, a=0,1); integers are simple.", new_claim_suggested=None))
R.append(dict(claim_id="C24", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.72, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("Scaling argument: pick $D\\in\\mathbb Z_{>0}$ with $Da_j$ integral. For algebraic integers $x$, $Dx$ is an algebraic integer, $h(Dx)=h(x)+O(1)$, and for $v\\notin S$, $\\log^+1/\\|D(x-a_j)\\|_v$ differs from $\\log^+1/\\|x-a_j\\|_v$ by at most $\\log 1/\\|D\\|_v$, nonzero for finitely many $v$; with l. 55 this gives $N(Dx,Da_j)=N(x,a_j)+O(1)$. Applying (11) to $\\tilde x=Dx$, $\\tilde a_j=Da_j$ yields (11) for $x$ outside a finite set. So the implication is valid (its conclusion is false anyway, see C06). "
  "Caveat: for $a_j\\in\\overline\\kappa\\setminus\\kappa$ the paper never defines $N(x,a_j)$ (needs extension of places); the l. 84 reduction to $a_j\\in\\kappa$ is separate."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
 passes=dict(restate="If (11) holds whenever all a_j are algebraic integers, it holds for all algebraic a_j.",
  attack="No instance breaks the implication; scaling by a common denominator works.",
  proof_steps="Asserted 'easy'; scaling argument fills it - GAP, fillable.",
  hypothesis_ledger="Needs N(x,a) defined for a in kappa-bar; D's prime support finite.",
  cross_statement="Consistent with C06; inherits C06's falsity only in the conclusion, not the implication."),
 alternate_readings=[], prover_hint="prove", prover_note="Scale x and a_j by a common denominator D; h and N change by O(1).", new_claim_suggested=None))
R.append(dict(claim_id="C27", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.6, severity=None, category=None,
 defect_location=None, exact_quote=None,
 evidence=("For algebraic integer $x$ the Remark's ideal $\\mathfrak h$ is trivial, so $a_\\infty=(1)$, $x_\\infty$ is a unit, and $a_0=\\prod p_i^{r_i-1}$ divides $\\prod_j(x-a_j)$ (with $a_j$ integral after C24); hence $y=\\prod_j(x-a_j)x_\\infty/x_0\\in O_K$. "
  "Inversion invariance of the chordal distance gives $m(1/y,\\infty)=m(y,0)$ for integral $y$; the first main theorem gives $h(y)=m(y,0)+N(y,0)+O(1)$, and $N(y,\\infty)=0$ for integral $y$ (reading $\\chi_v(y,\\infty)=1/|y|_v^\\vee$; the literal l. 19 definition $1/|y|_v$ would make $N(y,\\infty)\\le0$ unbounded, a definitional typo). Integrality verified in the instance: checks/C29_my0.py. "
  "GAP: integrality holds only because $x'$ is built from the factorisation of $x-a_j$, i.e. depends on $x$, while Theorem 2.1 asserts one $x'$ before 'all but finitely many $x$'; for a fixed non-unit $x'$ the claim fails. That is a defect of Theorem 2.1 / its use, not of this step under the paper's construction."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C29_my0.py"],
 passes=dict(restate="For algebraic integer x and x'=x_0/x_inf from the Remark, y=1/(x'Q(x)) in O_K and m(x'Q,inf)=m(y,0)=m(y,inf)-N(y,0)+O(1).",
  attack="Fixed x' (Thm 2.1 order) breaks integrality; x-dependent x' (actual construction) keeps it. Instance kappa=Q checked.",
  proof_steps="integrality OK (x-dependent x'); m(x'Q,inf)=m(y,0) OK; =h(y)-N(y,0)+O(1) OK; =m(y,inf)-N(y,0)+O(1) OK.",
  hypothesis_ledger="Uses a_j integral (C24) and x' depending on x.",
  cross_statement="Uniformity of O(1) in (19) over x-dependent x' not shown (e.g. the constant in the third case of (17), l. 378, involves |x'|_v)."),
 alternate_readings=["x' fixed (Thm 2.1 literal): false; x' depends on x (Remark): true."],
 prover_hint="unclear", prover_note="True with the x-dependent construction; formalise only over Q with x' = a_0.",
 new_claim_suggested="Theorem 2.1 quantifier order: x' is constructed from x yet claimed fixed before x; O(1) uniformity in x' unproved."))
R.append(dict(claim_id="C28", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.88, severity="minor",
 category="Misapplied result", defect_location="proof of Theorem 1.4, l. 478",
 exact_quote="there exists a constant c(κ) such that |y|_v ≤ c(κ)|y|_w for any Archimedean v, w",
 evidence=("False for algebraic integers in general: $\\kappa=\\mathbb Q(\\sqrt2)$, $y=(1+\\sqrt2)^n$ (units). The ratio of the two archimedean absolute values is $(1+\\sqrt2)^{2n}$, unbounded. checks/C28_units.py: n=10 ratio 4.52e7, n=40 ratio 4.19e30, norm +-1. "
  "Dirichlet's unit theorem only gives that each nonzero $y$ has a unit multiple $uy$ that is balanced. Local repair: $x_0$ is only defined up to units, so one may choose it to balance $y$ (and $y\\in K$, so the constant should be $c(K)$). Hence minor."),
 missing_hypothesis=None, stated_elsewhere=None, counterexample="kappa=Q(sqrt2), y=(1+sqrt2)^n",
 checks=["checks/C28_units.py"],
 passes=dict(restate="Exists c(kappa): for every nonzero algebraic integer y of kappa and all archimedean v,w, |y|_v <= c|y|_w.",
  attack="Units of a real quadratic field break it (verified).", proof_steps="Citation gives a weaker statement (up to units): WRONG as stated.",
  hypothesis_ledger="Needs freedom to multiply y by a unit; the paper does not say so.",
  cross_statement="y lies in K, not kappa; constant should be c(K)."),
 alternate_readings=["'for a suitable choice of generator x_0' - then true."],
 prover_hint="refute", prover_note="kappa=Q(sqrt2), y=(1+sqrt2)^n, ratio (1+sqrt2)^(2n).", new_claim_suggested=None))
R.append(dict(claim_id="C29", outcome="PROOF_DEFECT", error_detected=True, confidence=0.9, severity="critical",
 category="Invalid inference", defect_location="proof of Theorem 1.4, l. 484",
 exact_quote="m(y, 0) = ∑_{w ∈ S} log^+ (1 / ‖y‖_w) + O(1) = O(1).",
 evidence=("The bound from l. 478-480 controls only archimedean $w$. For non-archimedean $w\\in S$ (allowed, l. 13), $\\log^+1/\\|y\\|_w=\\mathrm{ord}_w(y)\\log\\mathcal N(\\mathfrak p_w)$ is unbounded for algebraic integers $y$. "
  "In the instance of the C06 counterexample ($\\kappa=K=\\mathbb Q$, $S=\\{\\infty,2,3\\}$, $a=(0,1)$, $x=3^{2^k}$, $x_0=a_0$ from the Remark, $x_\\infty=1$): $y=x(x-1)/a_0$ is integral with $\\mathrm{ord}_2y=k+2$, $\\mathrm{ord}_3y=2^k$, so $m(y,0)\\ge(k+2)\\log2+2^k\\log3$. checks/C29_my0.py: k=1: 4.28, k=4: 21.74, k=6: 75.86. "
  "So (20) does not follow; by C06 it is false."),
 missing_hypothesis="S = M_kappa^infty", stated_elsewhere=None,
 counterexample="kappa=Q, S={inf,2,3}, x=3^(2^k): m(y,0) >= (k+2)log2 + 2^k log3",
 checks=["checks/C29_my0.py"],
 passes=dict(restate="With v such that |y|_v = max over archimedean places >= 1, m(y,0)=O(1); hence (20).",
  attack="Non-arch places of S (verified); without the C28 unit repair the archimedean part is also unbounded.",
  proof_steps="choose v: OK; arch part O(1) given balanced y: OK (needs C28 repair); non-arch part of S: WRONG; (20): does not follow.",
  hypothesis_ledger="Silently uses S = M_inf.", cross_statement="Depends on C28 (false as stated) and C27 (OK)."),
 alternate_readings=["S = M_inf: step holds given unit-balanced y."],
 prover_hint="refute", prover_note="Witness kappa=Q, S={inf,2,3}, y=x(x-1)/a_0 with x=3^(2^k).", new_claim_suggested=None))
R.append(dict(claim_id="C30", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="critical",
 category="Invalid inference", defect_location="proof of Theorem 1.5, l. 492",
 exact_quote="Since x is simple, y = 1 / (x' Q(x)) is an algebraic integer, where q = 2.",
 evidence=("With the Remark's $x'=x_0/x_\\infty$: $(x-a_1)(x-a_2)$ carries $\\mathfrak h^{-2}$, but $a_\\infty=\\prod Q_i^{u_i+1}$ runs only over $Q_i\\in M_\\kappa-S$, so the $S$-part of $\\mathfrak h^{-2}$ is never cancelled. For $u_i=1$, $Q_i\\notin S$ the cancellation is exact (that is where simplicity enters), but at $S$-primes $y$ is not integral. "
  "Example: $\\kappa=\\mathbb Q$, $S=\\{\\infty,2\\}$, $a=(0,1)$, $x=(2k+1)/2$ (simple): $y=x(x-1)/a_0$ has denominator 4. checks/C30_simple.py: x=3/2 -> y=3/4, x=5/2 -> 15/4, x=9/2 -> 21/4, never integral. "
  "Then C28/C29 (stated for algebraic integers) cannot be applied. Theorem 1.5 is false anyway (C07)."),
 missing_hypothesis="S = M_kappa^infty (or x without denominators at S-primes)", stated_elsewhere=None,
 counterexample="kappa=Q, S={inf,2}, a=(0,1), x=(2k+1)/2: y has 2-adic valuation -2",
 checks=["checks/C30_simple.py"],
 passes=dict(restate="For simple x and q=2, y=1/(x'Q(x)) is an algebraic integer; the rest follows as for Theorem 1.4.",
  attack="Simple x with S-prime denominators (verified).",
  proof_steps="integrality: WRONG when h has S-primes; OK when S=M_inf; 'same way as Thm 1.4': inherits C29 WRONG.",
  hypothesis_ledger="Uses S=M_inf silently.", cross_statement="Remark's a_inf excludes S-primes; C27's integrality needed h trivial."),
 alternate_readings=["S = M_inf: integrality holds."],
 prover_hint="refute", prover_note="kappa=Q, S={inf,2}, x=3/2, a=(0,1): y=3/4.", new_claim_suggested=None))
for r in R:
    q = r["exact_quote"]
    assert q is None or q in paper, (r["claim_id"], q)
json.dump({"reviews": R}, open('audit/adversary_A2.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print("ok")
