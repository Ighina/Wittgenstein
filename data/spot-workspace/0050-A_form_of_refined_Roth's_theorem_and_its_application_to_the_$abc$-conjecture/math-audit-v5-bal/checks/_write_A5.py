import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper=open(r"../paper.md",encoding="utf8").read()
q21=r"\prod_{j=1}^q \left| \frac{x'}{x - a_j} \right|_{v+} \leq \left( \frac{2}{\delta_v} \right)_+^q \leq \left( \frac{2}{\delta_v} \right)_+^q"
q22=r"S_{x'}(x) \leq 2m (x'Q(x), \infty) + O(1), \tag{18}"
for s in (q21,q22): assert s in paper, s
ck="checks/C21_dropped_xprime.py"; bk="checks/C18_C19_bookkeeping.py"
R=[]
R.append(dict(claim_id="C16",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.85,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence="$\\log^+|Q|_w\\le\\log^+|x'Q|_w+\\log^+|1/x'|_w$ termwise, so $m(Q,\\infty)\\le m(x'Q,\\infty)+m(x',0)$ over $S_K$. $m(x',0)+N(x',0)=h(x')$ exactly (product formula; chordal $1/\\chi_v(y,0)$ sums to $\\log H_K(y)$), and the passage $\\log 1/\\chi\\leftrightarrow\\log^+$ costs an absolute constant ($\\le\\tfrac12\\log 2$ per archimedean place). The change of field $\\kappa\\to K$ uses $\\sum_{w|v}[K_w:\\kappa_v]=[K:\\kappa]$. All $O(1)$'s here are absolute: they do NOT depend on $x'$ or $x$ (the error-potential lead is refuted for this step).",
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[],
 passes=dict(restate="For any x' in K^*: m(Q(x),inf) <= m(x'Q(x),inf) + h(x') - N(x',0) + O(1), O(1) absolute.",
  attack="x' huge or tiny: inequality is termwise log^+ subadditivity, no failure.",
  proof_steps="field change OK; log^+ subadditivity OK; first main theorem for a=0 OK (exact).",
  hypothesis_ledger="needs x' != 0 (stated, K^*).",cross_statement="Consistent with C02 normalisations."),
 alternate_readings=[],prover_hint="prove",prover_note="log^+(ab) <= log^+ a + log^+ b at each place plus product formula.",new_claim_suggested=None))
R.append(dict(claim_id="C17",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.85,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence="$h(x')=m(x',\\infty)+N(x',\\infty)$ exactly (chordal distance to $\\infty$). $\\log^+|x'|\\le\\log^+|x-a_j|+\\log^+|x'/(x-a_j)|$; $m(x-a_j,\\infty)\\le m(x,\\infty)+O_{a_j}(1)$; $m(x,\\infty)=h(x)-N(x,\\infty)$. Constants depend only on the $a_j$, not on $x$ or $x'$.",
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[],
 passes=dict(restate="For each j, any x' in K^*, x != a_j: h(x') <= h(x)+N(x',inf)-N(x,inf)+m(x'/(x-a_j),inf)+O(1).",
  attack="no instance breaks termwise log^+ subadditivity.",proof_steps="all three lines OK.",
  hypothesis_ledger="x != a_j implicit (standing).",cross_statement="m, N over K vs kappa agree up to absolute O(1) (as in C16)."),
 alternate_readings=[],prover_hint="prove",prover_note="termwise log^+ subadditivity and first main theorem for infinity.",new_claim_suggested=None))
R.append(dict(claim_id="C18",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.85,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence="Symbolic bookkeeping (sympy, `checks/C18_C19_bookkeeping.py`): adding C15, C16, C17 and $m(x,\\infty)=h-N(x,\\infty)$ gives exactly $2h-N_{x'}(x)+S_{j,x'}(x)$. Output: `(15) RHS matches: True`. Constant $C_S$ and the $O(1)$'s from C15-C17 are independent of $x'$.",
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[bk],
 passes=dict(restate="(15) for each j, any x' in K^*.",attack="sign bookkeeping checked symbolically.",proof_steps="linear combination OK.",hypothesis_ledger="none beyond C15-C17.",cross_statement="uses C15 (not in batch) as stated."),
 alternate_readings=[],prover_hint="prove",prover_note="linear combination of C15, C16, C17.",new_claim_suggested=None))
R.append(dict(claim_id="C19",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.85,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence="Substituting $m(x,a_j)=h-N(x,a_j)+O(1)$, $m(x,\\infty)=h-N(x,\\infty)$ in (15) gives $(q-1)h\\le N(x,\\infty)+\\sum N(x,a_j)-N_{x'}+S_{j,x'}+O(1)$ for every $j$; averaging over $j$ gives (16) with $S_{x'}=\\frac1q\\sum_j S_{j,x'}$, and the second expression for $S_{x'}$ is correct since $m(x'Q,\\infty)$ does not depend on $j$. sympy output: `(16) equivalent: True`.",
 missing_hypothesis=None,stated_elsewhere=None,counterexample=None,checks=[bk],
 passes=dict(restate="(16).",attack="checked symbolically.",proof_steps="OK.",hypothesis_ledger="-",cross_statement="consistent with (15)."),
 alternate_readings=[],prover_hint="prove",prover_note="first main theorem plus average over j.",new_claim_suggested=None))
R.append(dict(claim_id="C20",outcome="NO_DEFECT_FOUND",error_detected=False,confidence=0.6,severity=None,category=None,
 defect_location=None,exact_quote=None,
 evidence="Case $|x-a_i|_v\\le\\delta_v/2$: both sub-cases are correct ($c_v=\\min\\{1,(\\delta_v/2+\\lambda_v)^{-(q-1)q}\\}$ works, independent of $x'$). Case all $|x-a_i|_v>\\delta_v/2$ (C21) is argued with a false bound (see C21); the correct bound $\\prod_j|x'/(x-a_j)|_{v+}\\le(2|x'|_v/\\delta_v)_+^q$ still gives (17) for FIXED $x'$ with $c_v=\\min\\{1,(\\delta_v/2+\\lambda_v)^{-(q-1)q},(2|x'|_v/\\delta_v)_+^{-q}\\}$. Random exact test of that repaired constant: `(17) with x'-dependent c_v, random fixed-x' tests, failures: 0`. But no $c_v$ independent of $x'$ exists: $q=2$, $a=(0,1)$, $x'=x^2$ gives ratio RHS/LHS $=1.0\\times10^{-12}$ at $x=10^6$ (`checks/C21_dropped_xprime.py`). So (17) is true as stated (constant allowed to depend on $x'$, x' fixed per Thm 2.1's quantifier order) and the defect of its proof is the C21 step, reported there.",
 missing_hypothesis=None,stated_elsewhere="Thm 2.1 fixes x' before x (assumptions.md).",counterexample=None,checks=[ck],
 passes=dict(restate="For each v in S and fixed x' there is c_v>0 with c_v prod_j |x'/(x-a_j)|_{v+} <= |x'Q(x)|_{v+}^q for all x != a_j.",
  attack="uniform-in-x' version refuted (x'=x^2); fixed-x' version survives.",
  proof_steps="case near a_i, |x'|<=delta/2: OK; near a_i, |x'|>delta/2: OK; far from all a_i: WRONG (C21) but repairable with x'-dependent constant.",
  hypothesis_ledger="q>=2 implicit for delta_v; x != a_j.",
  cross_statement="c_v depends on |x'|_v after repair; this matters because x' is later constructed from x (l. 395-401)."),
 alternate_readings=["c_v independent of x': false (x'=x^2 witness).","c_v may depend on fixed x': true."],
 prover_hint="prove",prover_note="for fixed x' take c_v = min(1,(delta/2+lambda)^{-(q-1)q},(2|x'|/delta)_+^{-q}); case split on min_i |x-a_i|.",new_claim_suggested=None))
R.append(dict(claim_id="C21",outcome="COUNTEREXAMPLE",error_detected=True,confidence=0.95,severity="critical",category="Counterexample",
 defect_location="proof of Thm 2.1, case |x-a_i|_v > delta_v/2 for all i, first inequality of the display (l. 377-378)",
 exact_quote=q21,
 evidence="From $|x-a_j|_v>\\delta_v/2$ one only gets $|x'/(x-a_j)|_v<2|x'|_v/\\delta_v$; the factor $|x'|_v$ is dropped. Exact check (`checks/C21_dropped_xprime.py`), $v=\\infty$ on $\\mathbb Q$, $q=2$, $a=(0,1)$, $\\delta=1$, $x=10$, $x'=1000$: `LHS = 100000/9 = 11111.11  RHS (2/delta)_+^q = 4  holds? False`; corrected bound $(2|x'|/\\delta)_+^q=4\\cdot10^6$ holds. Consequence: the constant in (17) must depend on $|x'|_v$, which (18)'s $O(1)$ inherits.",
 missing_hypothesis=None,stated_elsewhere=None,
 counterexample="kappa=Q, v archimedean, q=2, a_1=0, a_2=1, x=10, x'=1000: prod_j max(1,|x'/(x-a_j)|)=11111.1 > (2/delta)_+^2=4",
 checks=[ck],
 passes=dict(restate="If |x-a_i|_v > delta_v/2 for all i then prod_j |x'/(x-a_j)|_{v+} <= (2/delta_v)_+^q, for any x'.",
  attack="large |x'|_v breaks it immediately.",proof_steps="first inequality WRONG; second (multiply by |.|_+>=1) OK.",
  hypothesis_ledger="nothing bounds |x'|_v; the paper never assumes |x'|_v<=1.",cross_statement="feeds C20 (17) and C22 (18)."),
 alternate_readings=["If |x'|_v<=1 were assumed the bound holds, but no such assumption exists and x'=x_0/x_inf need not satisfy it."],
 prover_hint="refute",prover_note="witness q=2,a=(0,1),x=10,x'=1000 over R.",new_claim_suggested=None))
R.append(dict(claim_id="C22",outcome="PROOF_DEFECT",error_detected=True,confidence=0.72,severity="critical",category="Cross-statement inconsistency",
 defect_location="estimate (18), l. 383-387, combined with the construction of x' (l. 395-401)",
 exact_quote=q22,
 evidence="Logs of (17) summed over $S_K$ give $\\frac1q\\sum_j m(x'/(x-a_j),\\infty)\\le m(x'Q,\\infty)-\\frac1{q[K:\\mathbb Q]}\\sum_w n_w\\log c_w$, so (18) holds with $O(1)=-\\frac1{q[K:\\mathbb Q]}\\sum_w n_w\\log c_w$. Once C21 is repaired, $c_w\\le(2|x'|_w/\\delta_w)_+^{-q}$ and the $O(1)$ grows like $\\sum_{w\\in S_K}\\log^+|x'|_w$, i.e. it depends on $x'$; no $x'$-uniform version exists: $\\kappa=\\mathbb Q$, $S=\\{\\infty\\}$, $a=(0,1)$, $x'=x^2$ gives $S_{x'}(x)-2m(x'Q,\\infty)=2.25,\\,6.91,\\,13.8,\\,20.7$ at $x=10,10^3,10^6,10^9$ (`checks/C21_dropped_xprime.py`). For a fixed $x'$, (18) is true, but the proof's $x'=x_0/x_\\infty$ is built from ideals $\\mathfrak a_0,\\mathfrak a_\\infty$ that (per the Remark) come from the factorisation of $x$ and $x-a_j$. Also $N_{x'}(x)$ can only cancel the multiplicities in (16)->(19) if $x'$ depends on $x$. So $x'$ varies with $x$, and the $O(1)$ in (18) is not bounded over the infinite family of $x$. The paper hides this through the false C21 bound, which makes $c_v$ look $x'$-free.",
 missing_hypothesis=None,stated_elsewhere="Thm 2.1 fixes x' before x, but the construction (l. 395-401, Remark) makes x' depend on x.",
 counterexample="uniformity fails: x'=x^2, q=2, a=(0,1), S={inf}: S_{x'}(x)-2m(x'Q,inf) ~ log x -> infinity",
 checks=[ck],
 passes=dict(restate="S_{x'}(x) <= 2m(x'Q(x),inf) + O(1), O(1) bounded independently of x.",
  attack="fixed x': true; x' depending on x: O(1) unbounded (x'=x^2 witness).",
  proof_steps="log of (17) and sum over S: OK given (17); constant inherits x'-dependence: GAP/WRONG when x'=x'(x).",
  hypothesis_ledger="relies on c_v independent of x', which comes only from the false C21 bound.",
  cross_statement="contradicts the construction of x' from the ideal factorisation of x (l. 395-401 and Remark)."),
 alternate_readings=["x' fixed independently of x: (18) true (with x'-dependent constant), but then N_{x'}(x) cannot produce the truncated counting functions in (19).","x' constructed from x (as in the proof): O(1) is not uniform and (18) fails as used."],
 prover_hint="unclear",prover_note="prove for fixed x' (constant depending on |x'|_v); refute the x'-uniform version with x'=x^2.",
 new_claim_suggested="Step (16)->(19) with x'=x_0/x_inf (l. 389-401): N(x,inf)+sum_j N(x,a_j)-N_{x'}(x) <= Nbar(x,inf)+sum_j Nbar(x,a_j)+O(1) requires x' built from x, contradicting Thm 2.1's 'there exists x' such that all but finitely many x'."))
json.dump({"reviews":R},open("audit/adversary_A5.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
print("ok")
