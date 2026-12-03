import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(D, '..', 'paper.md'), encoding='utf8').read()
q15 = "m(Q(x), \\infty) \\geq \\sum_{j=1}^q m(x, a_j) - C_S,"
assert q15 in paper


def R(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, severity=None, category=None,
                defect_location=None, exact_quote=None, missing_hypothesis=None,
                stated_elsewhere=None, counterexample=None, alternate_readings=[],
                new_claim_suggested=None)
    base.update(k)
    return base


rev = []
rev.append(R(claim_id="C09", confidence=0.95,
 evidence="Symbolic check q=1..5: $1/\\prod(X-a_i)-\\sum_j A_j/(X-a_j)$ simplifies to 0 (`C09 identity: True`). Standard Lagrange partial fractions for distinct $a_j$.",
 checks=["checks/C09_C12_C13_exact.py"],
 passes={"restate": "For distinct a_1..a_q (q>=1) in a field and X not equal to any a_j: 1/prod(X-a_i)=sum_j A_j/(X-a_j), A_j=1/prod_{i!=j}(a_j-a_i).",
  "attack": "q=1: A_1=1 (empty product), holds. q=0: LHS 1, RHS 0 -- excluded (Theorem 2.1 needs q>=2 anyway).",
  "proof_steps": "none given; standard partial fractions OK",
  "hypothesis_ledger": "distinctness needed for A_j to be defined; stated l.204.",
  "cross_statement": "A_j nonzero, used by C12."},
 prover_hint="prove", prover_note="Induct on q or use Lagrange interpolation of the constant 1 (Finset prod/sum over Fin q, q>=1); field_simp."))
rev.append(R(claim_id="C11", confidence=0.93,
 evidence="Step 1: triangle inequality (valid for every absolute value, also ultrametric). Step 2: $|a_i-a_j|\\ge\\delta$, $|x-a_j|<\\delta/(2\\varkappa)$. Step 3: $1-1/(2\\varkappa)\\ge 1/(2\\varkappa)\\iff\\varkappa\\ge1$; $\\varkappa=1/2+(q-1)\\sigma/\\rho\\ge q-1/2\\ge 3/2$ for $q\\ge2$ since $\\sigma\\ge\\rho>0$.",
 checks=[],
 passes={"restate": "q>=2, distinct a_i, i!=j, |x-a_j|<delta/(2 kappa): |x-a_i| >= |a_i-a_j|-|x-a_j| >= delta(1-1/(2kappa)) >= delta/(2kappa).",
  "attack": "q=2 with equal |A|: kappa=3/2, all steps hold. Middle inequality is in fact strict.",
  "proof_steps": "triangle OK; min-gap OK; kappa>=1 OK",
  "hypothesis_ledger": "q>=2 (delta a min over a nonempty set) implicit, recorded in assumptions.md; rho>0 since every A_j!=0.",
  "cross_statement": "consistent with E_vj definition l.216."},
 prover_hint="prove", prover_note="abs_sub_abs_le_abs_sub + linarith, plus kappa>=1 from sigma/rho>=1 and q>=2."))
rev.append(R(claim_id="C12", confidence=0.96,
 evidence="Symbolic check q=1..5, every j: factorisation exact (`C12 factorisation: True`). Requires only $A_j\\ne0$ and $x\\ne a_i$.",
 checks=["checks/C09_C12_C13_exact.py"],
 passes={"restate": "sum_i A_i/(x-a_i) = A_j/(x-a_j) * (1+sum_{i!=j}(A_i/A_j)(x-a_j)/(x-a_i)).",
  "attack": "pure algebra; nothing to break.", "proof_steps": "factor out A_j/(x-a_j): OK",
  "hypothesis_ledger": "A_j!=0 automatic (reciprocal of a product of nonzero differences); x!=a_i implicit.",
  "cross_statement": "uses C09."},
 prover_hint="prove", prover_note="Finset.add_sum_erase then field_simp; ring."))
rev.append(R(claim_id="C13", confidence=0.85,
 evidence="The middle expression of the display uses $\\delta_v/(2q)$ and drops $|A_i/A_j|_v$, which is not what the bracket estimate on $E_{vj}$ (radius $\\delta_v/(2\\varkappa_v)$) yields. But the displayed middle inequality is still **true**: $1+\\sum_{i\\ne j}\\frac{A_i}{A_j}\\frac{x-a_j}{x-a_i}=\\prod_{i\\ne j}\\frac{a_j-a_i}{x-a_i}$, so with $t=|x-a_j|<\\delta/(2\\varkappa)\\le\\delta/(2q-1)$ its modulus is $\\ge(1+t/\\delta)^{-(q-1)}>((2q-1)/(2q))^{q-1}>q/(2q-1)=1-(q-1)\\frac{1/(2q)}{1-1/(2q)}$ (archimedean; ultrametric gives exactly 1). Last inequality checked for all q<5000 (`failures: []`); random search of 240000 points: 0 failures of either the middle or the final inequality. Correct route: bracket deviation $<(q-1)\\frac{\\sigma}{\\rho}\\frac{\\delta/(2\\varkappa)}{\\delta(1-1/(2\\varkappa))}=\\frac12$, giving $|Q|>|A_j|/(2|x-a_j|)\\ge\\rho/(2|x-a_j|)$. The final conclusion is sound. The middle display has the wrong constants, but the inequality it states is still valid, so it is not reported as an error.",
 checks=["checks/C13_C15_search.py", "checks/C09_C12_C13_exact.py"],
 passes={"restate": "q>=2, x in E_vj, x!=a_j: |Q(x)|_v > rho_v/(2|x-a_j|_v).",
  "attack": "random archimedean (real/complex) configs, scales 1e-3..1e2, q=2..5: 0 failures.",
  "proof_steps": "bracket via C12 OK; reverse triangle OK; numeric middle factor GAP (constants written are not the derived ones, but the written inequality is true); final >= rho/2 OK",
  "hypothesis_ledger": "q>=2, x!=a_j implicit; uses C11 and the sigma/rho bound.",
  "cross_statement": "intermediate uses 2q where E_vj (l.216) uses 2 kappa_v: inconsistent but harmless."},
 alternate_readings=["Reading 2q as a typo for 2 kappa_v and reinserting sigma_v/rho_v gives exactly the factor 1/2; the claim holds under both readings."],
 prover_hint="prove", prover_note="Use the product form |1+dev|=prod|a_j-a_i|/|x-a_i| or the bracket estimate with kappa; target the final inequality rho/(2|x-a_j|)."))
rev.append(R(claim_id="C14", confidence=0.85,
 evidence="From C13, $\\|Q\\|_v>(\\rho_v/2)^{n_v}/\\|x-a_j\\|_v$. If $\\|x-a_j\\|_v<1$, log^+ >= log gives line 1. If $\\|x-a_j\\|_v\\ge1$ the RHS is $-n_v\\log(2/\\rho_v)$, which is <0<=LHS when $\\rho_v<2$; and $\\rho_v\\ge2$ cannot occur here, because $|A_j|_v\\le\\delta_v^{-(q-1)}$ forces $\\delta_v<1$, hence $|x-a_j|_v<\\delta_v/(2\\varkappa_v)<1$. Line 2: for $i\\ne j$, C11 gives $\\log^+1/\\|x-a_i\\|_v\\le n_v\\log^+(2\\varkappa_v/\\delta_v)$; summing $q-1\\le q$ such terms is enough. The log^+ vs log hint is refuted.",
 checks=[],
 passes={"restate": "x in E_vj: log+||Q||_v > log+ 1/||x-a_j||_v - n_v log(2/rho_v) >= sum_i log+ 1/||x-a_i||_v - q n_v log+(2kappa/delta) - n_v log(2/rho_v).",
  "attack": "the only threat is the case ||x-a_j||>=1 with rho>=2; shown impossible.",
  "proof_steps": "log of C13 OK (case split needed, fillable); bounding the other terms by C11 OK",
  "hypothesis_ledger": "q>=2; x!=a_j; ||.||_v=|.|_v^{n_v}.",
  "cross_statement": "consistent with C11 and C13."},
 prover_hint="prove", prover_note="Case split on ||x-a_j||_v<1; use rho<=delta^{-(q-1)} to rule out rho>=2."))
rev.append(R(claim_id="C15", outcome="PROOF_DEFECT", error_detected=True, confidence=0.7, severity="minor",
 category="Invalid inference",
 defect_location="proof of Theorem 2.1, display l.255 with C_S of l.261",
 exact_quote=q15,
 evidence="(a) The local statement 'also true if $x\\notin\\cup_iE_{vi}$' holds: random search (archimedean, q=2..5, scales down to 1e-3 so that $\\rho_v>2$ occurs) gives 0 failures, minimum slack 1.79. The hint (the RHS can be positive when $\\rho_v>2$) is not a counterexample: the crude bound is positive, but the LHS is larger.\n(b) The summation step is wrong with the explicit constant. The local inequalities are about $\\log^+1/\\|x-a_i\\|_v$, but $m(x,a_j)$ is defined (l.37) through the chordal distance, and by l.44-47 it exceeds $\\frac1{[\\kappa:\\mathbb Q]}\\sum_{v\\in S}\\log^+1/\\|x-a_j\\|_v$ by up to $\\log C(|a_j|_v)$. That term is absent from $C_S$. Witness: $\\kappa=\\mathbb Q$, $S=\\{\\infty\\}$, $q=2$, $a_1=0,a_2=10$ ($\\rho=\\sigma=1/10$, $\\varkappa=3/2$, $\\delta=10$, $C_S=\\log20$), $x=10+t$:\n```\nt=0.01: m(Q,inf)=2.3066  sum m(x,a_j)-C_S=6.2305  holds=False\nt=0.0001: m(Q,inf)=6.9077  sum m(x,a_j)-C_S=10.8347  holds=False\nt=1e-06: m(Q,inf)=11.5129  sum m(x,a_j)-C_S=15.4399  holds=False\n```\nSo the displayed inequality with this $C_S$ is false. Repair: replace $C_S$ by $C_S+O(1)$, adding $\\frac1{[\\kappa:\\mathbb Q]}\\sum_{v\\in S}\\sum_j n_v\\log C(|a_j|_v)$. $C_S$ is never used explicitly later (it appears only at l.255 and l.261), so Theorem 2.1 is unaffected. Side note: with the literal non-archimedean $\\chi_v(x,\\infty)=1/|x|_v$ (l.18, no $\\vee$), $m(Q,\\infty)$ would contain $\\log|Q|_v<0$. Read as $1/|x|_v^\\vee$, there is no issue.",
 counterexample="kappa=Q, S={inf}, a_1=0, a_2=10, x=10+1/100: m(Q(x),inf)=2.307 < sum_j m(x,a_j)-C_S=6.231",
 checks=["checks/C13_C15_search.py"],
 passes={"restate": "(i) For x outside all E_vi the C14 inequality holds; (ii) summing over v in S, m(Q(x),inf) >= sum_j m(x,a_j) - C_S with C_S exactly as at l.261.",
  "attack": "(i) random search, no failure; (ii) explicit counterexample above.",
  "proof_steps": "outside-E case OK (asserted 'obviously', true numerically; GAP); passage from log^+ sums to m(x,a_j) and m(Q,inf) WRONG by an omitted constant from l.44-47",
  "hypothesis_ledger": "needs the comparison constant C(|a_j|_v) of l.44-47, which C_S does not include.",
  "cross_statement": "m defined via chordal distance (l.37) and the log^+ form (l.49-55) agree only up to O(1); C_S treats them as equal."},
 alternate_readings=["If m(x,a) is read as the log^+ expression of l.49-55 (which the paper itself writes as '+O(1)'), then (ii) holds with C_S, given (i). Under the literal definition at l.37 the explicit constant is wrong; with C_S read as 'C_S+O(1)' the claim holds."],
 prover_hint="refute", prover_note="Literal reading: refute with kappa=Q, a=(0,10), x=10+1/100 (archimedean place only). If formalised with log^+ proximities or C_S+O(1), prove instead."))
json.dump({"reviews": rev}, open(os.path.join(D, 'audit', 'adversary_A4.json'), 'w', encoding='utf8'),
          ensure_ascii=False, indent=1)
print("ok")
