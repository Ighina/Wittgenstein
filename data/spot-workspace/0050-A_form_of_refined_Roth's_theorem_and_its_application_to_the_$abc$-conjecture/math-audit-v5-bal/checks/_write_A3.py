import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = open(os.path.join(D, '..', 'paper.md'), encoding='utf8').read()
q08 = "For any nonzero relatively prime integers \\( a, b, c \\) such that \\( a + b = c \\) and that one of \\( a, b, c \\) only has prime factors of power 1, we have"
q31 = "h\\left(\\frac{a}{c}\\right) \\leq \\overline{N}\\left(\\frac{a}{c}, 0\\right) + \\overline{N}\\left(\\frac{a}{c}, -1\\right) + \\overline{N}\\left(\\frac{a}{c}, \\infty\\right) + O(1)"
for q in (q08, q31):
    assert q in P, q
fam = ("Family $a=1,\\ b=3^{2^k}-1,\\ c=3^{2^k}$: pairwise coprime, $a+b=c$, and $a=1$ has no prime factors, so the condition "
       "'only has prime factors of power 1' holds vacuously. Since $2^{k+2}\\mid b$, $r(abc)=3\\,r(b)\\le 3b/2^{k+1}$ and "
       "$\\max/r(abc)\\ge 2^{k+1}/3\\to\\infty$. `checks/C08_counterexample.py` gives max/rad = 1.5, 2.7, 5.33, 10.67, 21.33, "
       "42.67, 85.33, 170.67 for k=1..8. Also $2+3^{10}\\cdot109=23^5$ ($a=2$, squarefree and not a unit) gives ratio 427.9.")
R = [
 {"claim_id": "C08", "outcome": "COUNTEREXAMPLE", "error_detected": True, "confidence": 0.95, "severity": "critical",
  "category": "Counterexample",
  "defect_location": "Theorem 1.6 statement (l. 161-168); the proof breaks at (21) (l. 498)", "exact_quote": q08,
  "evidence": fam + " The rearrangement $(-1)+3^{2^k}=3^{2^k}-1$ can put the squarefree element in any position, so the proof's 'say, c does' is covered. "
  "Where the proof fails: (12) of Theorem 1.5 bounds $h$ by the valence functions $N$, which count multiplicity. (21) silently replaces them by the truncated $\\overline N$ for $x-0=a/c$ and $x+1=-b/c$, whose numerators $a,b$ need not be squarefree. "
  "Only $\\overline N(a/c,\\infty)=N(a/c,\\infty)$ is justified by $c$ squarefree. See C31.",
  "missing_hypothesis": None, "stated_elsewhere": None,
  "counterexample": "a=1, b=3^(2^k)-1, c=3^(2^k); max/r(abc) >= 2^(k+1)/3, unbounded",
  "checks": ["checks/C08_counterexample.py"],
  "passes": {"restate": "There is an absolute C such that for all nonzero pairwise coprime integers with a+b=c and one of them squarefree, max|.| <= C r(abc). This is abc with eps=0 on a restricted class.",
             "attack": "The a=1 family refutes it. With non-unit squarefree a=2 one instance gives ratio 428. The claim is abc at eps=0, which is believed false.",
             "proof_steps": "(21) WRONG (N replaced by Nbar without justification); radical formulas OK; (22) and (23) follow from (21); C33 OK given a+b+c=0; (24)=>(13) OK over Q, with the finitely many exceptions absorbed into C.",
             "hypothesis_ledger": "Squarefree c is used only for the simplicity of a/c and for N(.,inf)=Nbar(.,inf). Nothing makes a or b squarefree, which (21) needs.",
             "cross_statement": "Theorem 1.5/(12) is stated with N and Conjecture 1.2/(9) with Nbar. The proof of 1.6 uses (12) as if it were (9)."},
  "alternate_readings": ["If 'only has prime factors of power 1' excludes units (the squarefree element must be >1), the a=1 family no longer applies. The claim is then still unproved, because (21) fails (the C31 gap grows like (k+1)log 2), and it is an eps=0 abc statement on a subclass: open and believed false."],
  "prover_hint": "refute", "prover_note": "Witness a=1, b=3^(2^k)-1, c=3^(2^k): 2^(k+2) | b, so max/rad >= 2^(k+1)/3, which exceeds any C.",
  "new_claim_suggested": None},
 {"claim_id": "C31", "outcome": "PROOF_DEFECT", "error_detected": True, "confidence": 0.92, "severity": "critical",
  "category": "Invalid inference",
  "defect_location": "proof of Theorem 1.6, display (21) (l. 498)", "exact_quote": q31,
  "evidence": "(12) reads $h(x)\\le N(x,\\infty)+N(x,a_1)+N(x,a_2)+O(1)$, where $N$ counts $\\mathrm{ord}_v$ ((5),(6)). For $x=a/c$, $a_1=0$, $a_2=-1$, $N(x,0)$ and $N(x,-1)$ count $\\mathrm{ord}_v(a)$ and $\\mathrm{ord}_v(b)$ with multiplicity. "
  "Since $\\overline N\\le N$, (21) is strictly stronger than (12) and does not follow from it. $c$ squarefree only gives $N(x,\\infty)=\\overline N(x,\\infty)$. "
  "`checks/C31_multiplicity.py` ($\\kappa=\\mathbb Q$, $S=\\{\\infty\\}$, triple $3^{2^k}+(1-3^{2^k})+(-1)=0$, $x=A/C$ with $C=-1$ squarefree), for k=3,5,7: $h=8.79,35.16,140.62$; $\\sum N=17.58,70.31,281.24$, so (12) holds trivially; "
  "$\\sum\\overline N=7.11,32.10,136.18$; the gap $h-\\sum\\overline N=1.67,3.06,4.45$ grows like $(k+1)\\log 2$, so no $O(1)$ works and (21) is false. The three radical formulas for $\\overline N(a/c,\\cdot)$ that follow are correct.",
  "missing_hypothesis": None, "stated_elsewhere": None,
  "counterexample": "x = 3^(2^k)/(-1), i.e. a/c with c=-1 squarefree: h(x) - sum Nbar ~ (k+1) log 2, unbounded",
  "checks": ["checks/C31_multiplicity.py"],
  "passes": {"restate": "For simple x=a/c with c squarefree: h(a/c) <= Nbar(a/c,0)+Nbar(a/c,-1)+Nbar(a/c,inf)+O(1).",
             "attack": "The family with highly 2-divisible b refutes it.",
             "proof_steps": "'applying (12)' WRONG: (12) is for N, not Nbar; radical identities OK.",
             "hypothesis_ledger": "Simplicity of x, the hypothesis of Thm 1.5, is satisfied. No hypothesis gives truncation for a or b.",
             "cross_statement": "(12) [Thm 1.5] vs (9) [Conj 1.2]: (21) is an instance of the unproved (9), not of (12)."},
  "alternate_readings": ["If (12) is read with Nbar (as a misprint), Theorem 1.5 itself is false on the same family, and its proof (the Thm 1.4 route, with y an algebraic integer) only gives N."],
  "prover_hint": "refute", "prover_note": "Over Q with S={inf}: x=3^(2^k) (c=1) gives h - sum Nbar >= (k+1)log2 - log 3, unbounded.",
  "new_claim_suggested": None},
 {"claim_id": "C32", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.7, "severity": None, "category": None,
  "defect_location": None, "exact_quote": None,
  "evidence": "Given (21), (22) follows by summing the three radical formulas into $\\overline N(y,E)$ (the primes of $a,b,c$ are disjoint by coprimality). (23) is the same argument for $b/c$, which is also simple because $c$ is squarefree. With C33, (24) follows. "
  "Over $\\mathbb Q$, $h(y)=\\log\\max(|a|,|b|,|c|)$ and $\\overline N(y,E)\\le\\log r(abc)$, so (24) gives (13), with the finitely many exceptional $x$ of Theorem 1.5 absorbed into $C$. "
  "Each step is a valid implication. The conclusion is false only because its input (21) is false (C31), and (13) itself is refuted (C08).",
  "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None, "checks": [],
  "passes": {"restate": "(21), its analogue for b/c, and C33 => h(y) <= Nbar(y,E)+O(1) => (13).",
             "attack": "Steps checked as implications; the claim inherits C31.",
             "proof_steps": "(22) OK given (21); (23) OK given its analogue; combination OK; (24)=>(13) OK.",
             "hypothesis_ledger": "Squarefree c is also used for the simplicity of b/c.",
             "cross_statement": "E is only referenced to [3] 5.6.1, not defined in the paper; harmless here."},
  "alternate_readings": [], "prover_hint": "unclear",
  "prover_note": "Valid as an implication from (21); not formalisable (heights); must not be credited as establishing (13).",
  "new_claim_suggested": None},
 {"claim_id": "C33", "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": 0.88, "severity": None, "category": None,
  "defect_location": None, "exact_quote": None,
  "evidence": "With $a+b+c=0$ and $x=a/c$, the point $y=[x:-1-x:1]$ is the image of $x$ under a linear embedding $\\mathbb P^1\\to\\mathbb P^2$. So $h(y)=h(x)+O(1)$ and $h(b/c)=h(-1-x)=h(x)+O(1)$, and the identity holds over any $\\kappa$. "
  "`checks/C33_height.py` (20000 random coprime triples over $\\mathbb Q$): $\\max|h(y)-\\max(h(a/c),h(b/c))|=0.347$. Without the relation $a+b+c=0$ it fails ($y=[q:p:pq]$ gives differences 9.2 and 13.8 for growing primes), but the context fixes the relation.",
  "missing_hypothesis": None, "stated_elsewhere": "a+b+c=0 is stated at l. 500", "counterexample": None, "checks": ["checks/C33_height.py"],
  "passes": {"restate": "For an abc-point y=[a:b:c] with a+b+c=0: h(y)=max{h(a/c),h(b/c)}+O(1).",
             "attack": "Fails for general [a:b:c]; holds under a+b+c=0.",
             "proof_steps": "The 'easy to show' step can be filled by comparing heights under a linear map.",
             "hypothesis_ledger": "Needs a+b+c=0, which the context supplies.",
             "cross_statement": "The paper switches from a+b=c (Thm 1.6) to a+b+c=0 (proof); a sign convention only, harmless."},
  "alternate_readings": ["For arbitrary y=[a:b:c]: false (h(y) can equal h(a/c)+h(b/c)). In context, with a+b+c=0: true."],
  "prover_hint": "prove", "prover_note": "Over Q with coprime integers a,b,c and a+b+c=0, both sides equal log max(|a|,|b|,|c|) up to log sqrt 2.",
  "new_claim_suggested": None},
]
json.dump({"reviews": R}, open(os.path.join(D, 'audit', 'adversary_A3.json'), 'w', encoding='utf8'), indent=1, ensure_ascii=False)
print("ok")
