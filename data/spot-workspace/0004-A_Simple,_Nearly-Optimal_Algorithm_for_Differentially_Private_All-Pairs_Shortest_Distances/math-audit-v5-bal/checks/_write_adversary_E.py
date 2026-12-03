import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
paper = open('../paper.md', encoding='utf8').read()
q37 = "where the first inequality follows from Bernoulli's inequality, and the last inequality follows from |A^r_i| · t ≤ n."
q35 = "Lemma 4.4. $|A_{i}| \\geq (t/4) \\cdot n^{1-(i+1)/k}$ for all $i \\in [k-1]$ with probability at least $1 - 1/(2n^{2})$"
for q in (q37, q35):
    assert q in paper, q
cx37 = ("n=4096=2^12, k=3 (allowed: 2<=3<=12), i=1: |A^r_1|=n^{1/3}=16, t=ceil(100*16*ln 4096)=13309, |A^r_1|*t=212944 > 4096. "
        "Also k=12 (=floor(log2 n)), i=1: |A^r_1|=1024, t=1664, product 1,703,936 > n.")
cx35 = ("n=4096, k=3, i=1: Lemma 4.4 asserts |A_1| >= (t/4)*n^{1/3} = 53236 > n = 4096, impossible since A_1 is a subset of V; the event has probability 0, not >= 1-1/(2n^2). "
        "Generally for every n>=8 with k=floor(log2 n), i=1: (t/4)n^{1-2/k} >= 25 n^{1-1/k} ln n > n (since n^{1/k}<4).")
script_out = ("checks/C37_C35_counterexample.py output: `4096 3 1 16.0 13309 212944 4096 53236 YES  C37 FAILS`; `4096 12 1 1024.0 1664 1703936 4096 425984 YES  C37 FAILS`; "
              "`1000000 3 1 100.0 138156 13815600 1000000 3453900 YES  C37 FAILS`; `n in [8,2e5] with k=floor(log2 n), i=1 where (t/4)n^{1-2/k} <= n: 0`. "
              "checks/C38_tail.py: `n=4096,k=2: t= 53234 E[X_{k-1}]= 4095.99 t/2= 26617.0 E>=t/2? False`.")
R = []
R.append(dict(claim_id="C32", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.92, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence="With $u\\in C^r(w_1)\\cap C^r(w_2)$: $d(w_1,u)<d(u,A^r_i-\\{w_1\\})\\le d(u,w_2)$ (as $w_2\\in A^r_i-\\{w_1\\}$) and symmetrically $d(w_2,u)<d(u,w_1)$; with symmetric $d$ (undirected graph) this gives $d(u,w_1)<d(u,w_1)$. Brute force over 300 random weighted connected graphs: `intersecting cluster pairs: 0`.",
    missing_hypothesis=None, stated_elsewhere="Symmetry of d: G is undirected (abstract).", counterexample=None,
    checks=["checks/C32_disjoint.py"],
    passes=dict(restate="For all r,i and distinct w1,w2 in A^r_i: C^r(w1) ∩ C^r(w2)=∅ with C^r(w)={u: d(w,u)<d(u,A^r_i-{w})}.",
                attack="Ties, u=w, two-centre sets, random graphs: no violation.",
                proof_steps="d(w1,u)<d(u,a1) OK(def); d(u,a1)<=d(u,w2) OK(min); d(u,w2)<d(u,a2) OK(def+symmetry); d(u,a2)<=d(u,w1) OK; contradiction OK",
                hypothesis_ledger="w1≠w2 used to place w2 in A-{w1}; symmetry of d used implicitly (undirected graph).",
                cross_statement="Consistent with its use in the tree construction (forest claim)."),
    alternate_readings=[], prover_hint="prove",
    prover_note="Pick u in both; min over A-{w1} <= d(u,w2) and vice versa; symmetric d gives d(u,w1)<d(u,w1).",
    new_claim_suggested=None))
R.append(dict(claim_id="C33", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence="By exchangeability of the sampling (uniform vertex, then uniform subset of the remainder) every vertex has the same marginal probability; the inductive computation reduces to identity C34, verified symbolically (lhs-rhs=0). The term $\\mathbb{P}[u\\in A^r_i-A^r_{i+1}]$ is written unconditionally but used as the conditional given $u\\notin A^r_{i+1}$ (notational). Set sizes $n^{1-(i+1)/k}$ need not be integers (implicit rounding; harmless for uniformity, perturbs the exact value $n^{-(i+1)/k}$ slightly). Uniformity for $A_i$ follows from symmetry and independence across $r$.",
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C34_identity.py"],
    passes=dict(restate="P[u∈A^r_i] is the same for all u (=|A^r_i|/n=n^{-(i+1)/k}), and likewise P[u∈A_i].",
                attack="Uniformity is immediate from vertex-permutation symmetry of the procedure; no counterexample.",
                proof_steps="base i=k-1 OK; recursion P=p_{i+1}+(1-p_{i+1})·m/(n-|A_{i+1}|) OK (conditional prob); identity OK (C34); A_i via independence OK",
                hypothesis_ledger="Integrality of n^{1-(i+1)/k} implicit (notational GAP).",
                cross_statement="Lemmas 4.4/4.5 use 'A^r_i is a uniform random subset' — true by symmetry."),
    alternate_readings=["'uniform' = equal across vertices (true by symmetry)", "'uniform' = exactly n^{-(i+1)/k} (true when the sizes are integers)"],
    prover_hint="prove", prover_note="Symmetry argument; the numeric part is identity C34.", new_claim_suggested=None))
R.append(dict(claim_id="C34", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.97, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence="With $a=n^{-(i+2)/k}$: $(1-a)\\cdot\\frac{n^{1-(i+1)/k}-n^{1-(i+2)/k}}{n(1-a)}=n^{-(i+1)/k}-a$, so the sum is $n^{-(i+1)/k}$. sympy: `simplify(lhs-rhs) = 0`; exact checks at (n,k,i)=(16,4,1),(64,3,1),(4096,6,3),(10^6,5,2): 0.",
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C34_identity.py"],
    passes=dict(restate="n^{-(i+2)/k}+(1-n^{-(i+2)/k})(n^{1-(i+1)/k}-n^{1-(i+2)/k})/(n-n^{1-(i+2)/k})=n^{-(i+1)/k}, n>1.",
                attack="Denominator zero only if n=1 or (i+2)/k=0; excluded.", proof_steps="algebra OK",
                hypothesis_ledger="n>1 and (i+2)/k≠0 needed for a nonzero denominator.", cross_statement="—"),
    alternate_readings=[], prover_hint="prove",
    prover_note="Write n - n^{1-c} = n(1-n^{-c}), cancel (1-n^{-c}) (nonzero since n>1, c>0), rpow_add/rpow_sub.",
    new_claim_suggested=None))
R.append(dict(claim_id="C35", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.93, severity="critical", category="Counterexample",
    defect_location="Lemma 4.4 statement (l.256) and the last step of the E[X_i] display (l.249-254, justified at l.300)", exact_quote=q35,
    evidence="The lower bound $(t/4)n^{1-(i+1)/k}$ exceeds $n\\ge|A_i|$ for small $i$ within the stated range $2\\le k\\le\\lfloor\\log n/\\log 2\\rfloor$, so the event has probability 0. " + cx35 + " " + script_out +
             " The proof breaks at $\\mathbb{E}[X_i]>(t/2)|A^r_i|$, which needs $|A^r_i|t<n$ (C37); $|A^r_i|t\\approx100\\,n^{1-i/k}\\log n$ exceeds $n$ unless $n^{i/k}\\ge100\\log n$. Secondary gap: $X_i=|A_i|$ is not Binomial (fixed-size samples are dependent across vertices), so Lemma 2.5 (stated for Binomial) is applied outside its hypothesis; fixable via negative association. Lemma 4.5 conditions on this bound for $|A_{i+1}|$ and inherits the defect.",
    missing_hypothesis=None, stated_elsewhere=None, counterexample=cx35,
    checks=["checks/C37_C35_counterexample.py", "checks/C36_bernoulli.py", "checks/C38_tail.py"],
    passes=dict(restate="Under 2<=k<=floor(log2 n), t=ceil(100 n^{1/k} log n): P[for all i in [k-1]: |A_i| >= (t/4)n^{1-(i+1)/k}] >= 1-1/(2n^2).",
                attack="i=1 with k=floor(log2 n): bound ≈ 25 n^{1-1/k} log n > n for every n>=8; also n=4096,k=3 and n=10^6,k=3.",
                proof_steps="p_i formula OK; E[X_i]=n(1-(1-a/n)^t) OK; >= n(1-1/(1+at/n)) OK (C36); = at/(1+at/n) OK; > (t/2)a WRONG unless at<n (C37 false); Chernoff on X_i GAP (not Binomial); E[X_{k-1}]>=t/2 WRONG when t>n (n=4096,k=2); tail value OK (C38); union bound OK",
                hypothesis_ledger="Only stated hypothesis is the range of k (l.222); the proof additionally needs |A^r_i|t<=n for all i, false in that range and assumed nowhere.",
                cross_statement="Lemma 4.5 conditions on |A_{i+1}|>=(t/4)n^{1-(i+2)/k} and inherits the defect for small i+1."),
    alternate_readings=["log natural vs base 2: base 2 makes t larger and the counterexample stronger",
                        "asymptotic reading for fixed k with n^{1/k}>=100 log n: then it holds, but the paper explicitly allows k up to floor(log2 n) (n^{1/k}=2) and uses that endpoint (l.358)"],
    prover_hint="refute", prover_note="Witness n=4096,k=3,i=1: (t/4)*16=53236>4096>=|A_1|, so the event is empty (formalise as bound > n).",
    new_claim_suggested=None))
R.append(dict(claim_id="C36", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.9, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence="$(1-x)^t(1+x)^t=(1-x^2)^t\\le1$ and $(1+x)^t\\ge1+xt$ give $(1-x)^t\\le1/(1+xt)$ on $[0,1]$; the paper's 'Bernoulli' attribution is right when applied to $(1+x)^t$. Exact check: `violations ...: 0`; the equality $n(1-1/(1+at/n))=at/(1+at/n)$ verified. The final '$>(t/2)|A^r_i|$' line of the display depends on C37 and is false in general (reported on C37/C35).",
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C36_bernoulli.py"],
    passes=dict(restate="x in [0,1], t in N: (1-x)^t <= 1/(1+xt).", attack="x=0,1, t=0,1, 41x60 exact rational grid: no violation.",
                proof_steps="(1-x^2)^t<=1 OK; Bernoulli on (1+x)^t OK; equality step OK; last '>' step WRONG (belongs to C37)",
                hypothesis_ledger="|x|<=1 needed for (1-x^2)^t<=1.", cross_statement="Last line of the display relies on C37."),
    alternate_readings=[], prover_hint="prove",
    prover_note="one_add_mul_le_pow for (1+x)^t, then (1-x)^t(1+x)^t=(1-x^2)^t<=1 via pow_le_one.", new_claim_suggested=None))
R.append(dict(claim_id="C37", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.95, severity="critical", category="Counterexample",
    defect_location="proof of Lemma 4.4, justification of the last inequality of the E[X_i] display (l.300)", exact_quote=q37,
    evidence="$|A^r_i|\\,t=n^{1-(i+1)/k}\\lceil100n^{1/k}\\log n\\rceil\\approx100\\,n^{1-i/k}\\log n$, which is $\\le n$ only if $n^{i/k}\\ge100\\log n$. In the stated range (l.222) this fails for $i=1$ whenever $k=\\lfloor\\log_2 n\\rfloor$ and for many other $(n,k)$; even $i=k-1$ ($|A^r_i|=1$, need $t\\le n$) fails for $k=2$, $n=4096$. " + cx37 + " " + script_out +
             " Hence $\\mathbb{E}[X_i]>(t/2)|A^r_i|$ is unsupported (impossible when $(t/2)|A^r_i|\\ge n$), which sinks Lemma 4.4.",
    missing_hypothesis=None, stated_elsewhere=None, counterexample=cx37, checks=["checks/C37_C35_counterexample.py"],
    passes=dict(restate="For n>=2, 2<=k<=floor(log2 n), i in [k-1]: n^{1-(i+1)/k}·ceil(100 n^{1/k} ln n) <= n.",
                attack="n=4096,k=3,i=1: 212944>4096. Holds only for i near k-1 and n large.",
                proof_steps="asserted without proof: WRONG",
                hypothesis_ledger="No stated hypothesis implies it; it would need n^{1/k}>=100 log n, incompatible with the allowed n^{1/k}=2.",
                cross_statement="Conflicts with the paper's own range of k (l.222, l.358)."),
    alternate_readings=["log base 2 or e: both fail (base 2 worse)", "strict '<' is needed for the strict '>' in the display; even '<=' fails"],
    prover_hint="refute", prover_note="Witness n=4096,k=3,i=1: 16*13309 > 4096 (bound ln 4096 > 8 to get t >= 12800).",
    new_claim_suggested=None))
R.append(dict(claim_id="C38", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.85, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence="$\\exp(-(50/8)n^{1/k}\\ln n)=n^{-6.25n^{1/k}}\\le n^{-6.25}\\le1/(2n^3)$ since $n^{3.25}\\ge2$ for $n\\ge2$. mpmath grid n in {2..10^6}, k<=39: holds, max ratio 0.195. NOTE (routed to C37/C35): the preceding sentence '$E[X_i]\\ge E[X_{k-1}]\\ge t/2$' needs $t\\le n$, false e.g. n=4096,k=2 (`E[X_{k-1}]=4095.99 < t/2=26617`). Also Lemma 2.5 is stated for Binomial while $X_i=|A_i|$ is not Binomial (GAP).",
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=["checks/C38_tail.py"],
    passes=dict(restate="n>=2, k>=1: exp(-(50/8) n^{1/k} log n) <= 1/(2n^3).", attack="n=2, k large: lhs -> 2^{-6.25}=0.013 <= 1/16. OK.",
                proof_steps="exp(-c log n)=n^{-c} OK; n^{1/k}>=1 OK; n^{-6.25}<=1/(2n^3) OK; E[X_{k-1}]>=t/2 WRONG in general (C37)",
                hypothesis_ledger="n>=2 used; k>=1.", cross_statement="Its input E[X_i]>=t/2 depends on C37."),
    alternate_readings=["log base 2: exp(-c log2 n)=n^{-c/ln 2}, even smaller; holds"],
    prover_hint="prove", prover_note="Rewrite as n^{-(50/8)n^{1/k}}; use n^{1/k}>=1 and n^{-6.25}<=n^{-3}/2 for n>=2.",
    new_claim_suggested=None))
json.dump({"reviews": R}, open('audit/adversary_E.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print("ok", len(R))
