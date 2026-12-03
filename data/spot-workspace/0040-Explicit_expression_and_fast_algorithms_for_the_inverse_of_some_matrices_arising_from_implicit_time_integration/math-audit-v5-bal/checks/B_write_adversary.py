import json
A = r"data/spot-workspace/0040-Explicit_expression_and_fast_algorithms_for_the_inverse_of_some_matrices_arising_from_implicit_time_integration/"
paper = open(A + "paper.md", encoding="utf8").read()
CHK = ["checks/B_thm22_binom.py"]
L0 = "C08 three forms agree; C12 HV; (2.3); C13 sum; C10 product form; C14/C15 Cor 2.3: all OK"
L1 = "C11 binomial-form failures: 54 (all with n odd and exactly one of i,j = 0), e.g. n=1 c=(0,1) i=0 j=1 W_true=-1 binom_form=1"
L2 = "n=1..5: gbinom(c_n,c_0) via (2.9) with c_k=k = -1,1,-1,1,-1 = (-1)^n; 0<i<n match binom(n,i): True"
L3 = "(2.8) formula extended to i=0, n=3: 1"


def rv(**k):
    base = dict(outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.9, severity=None,
                category=None, defect_location=None, exact_quote=None, evidence="",
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=CHK,
                passes={}, alternate_readings=[], prover_hint="prove", prover_note="",
                new_claim_suggested=None)
    base.update(k)
    return base


R = []
R.append(rv(
    claim_id="C08", confidence=0.95,
    evidence="All three expressions of (2.8) agree: $\\prod_{k>i}(c_i-c_k)=(-1)^{n-i}\\prod_{k>i}(c_k-c_i)$, and $\\prod_{k=0}^{n-i-1}(c_{n-k}-c_i)$ lists $k=n,\\dots,i+1$. Exact sympy check on $n\\le5$, random integer nodes and $c_k=k$:\n```\n" + L0 + "\n```",
    passes=dict(restate="For distinct c and 0<i<n, the three displayed expressions of binom(c_n,c_i) are equal.",
                attack="n=2..5, random distinct integers and c_k=k: equal exactly.",
                proof_steps="sign count of the n-i reversed factors: OK",
                hypothesis_ledger="distinctness only needed for nonzero denominators.",
                cross_statement="Extending the last form of (2.8) to i=0 gives P/prod_{k=1}^n(c_k-c_0), which differs from (2.9) by (-1)^n (see C09)."),
    prover_note="field_simp after rewriting prod_{k>i}(c_i-c_k) = (-1)^{n-i} prod_{k>i}(c_k-c_i) (Finset.prod_neg, prod_range_reflect)."))
R.append(rv(
    claim_id="C09", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.93,
    severity="critical", category="Sign/Arithmetic error",
    defect_location="(2.9), l. 217, definition of binom(c_n,c_0), and the claim at l. 221 that with c_i=i it is the binomial coefficient",
    exact_quote="\\binom{c_n}{c_0} = \\frac{(-1)^n \\prod_{k=0}^{n-1} (c_n - c_k)}",
    evidence="(2.9) puts a factor $(-1)^n$ in $\\binom{c_n}{c_0}$. With $c_k=k$ this gives $(-1)^n n!/n! = (-1)^n$, not $\\binom{n}{0}=1$, so the sentence 'Setting $c_n=n$ and $c_i=i$, it is clear that $\\binom{c_n}{c_i}$ is the binomial coefficient' is false for $i=0$, $n$ odd. The value consistent with (2.8) (and with Theorem 2.2) is $\\prod_{k=0}^{n-1}(c_n-c_k)/\\prod_{k=0}^{n-1}(c_{n-k}-c_0)$, without $(-1)^n$: the last form of (2.8) at $i=0$ is $P/((-1)^n\\prod_{k=1}^n(c_0-c_k)) = P/\\prod_{k=1}^n(c_k-c_0)$. Script output:\n```\n" + L2 + "\n" + L3 + "\n```",
    counterexample="n=1, c_0=0, c_1=1: (2.9) gives binom(c_1,c_0) = (-1)(1-0)/(1-0) = -1, but binom(1,0)=1.",
    passes=dict(restate="binom(c_n,c_n)=1, binom(c_n,c_0)=(-1)^n P/prod_{k=0}^{n-1}(c_{n-k}-c_0); for c_k=k, binom(c_n,c_i)=n!/(i!(n-i)!) for all 0<=i<=n.",
                attack="c_k=k, n odd, i=0: value -1.",
                proof_steps="'it is clear': OK for 0<i<n and i=n; WRONG for i=0 when n odd.",
                hypothesis_ledger="none relevant",
                cross_statement="Breaks the binomial form of Theorem 2.2 (C11) for n odd with exactly one of i,j = 0; Corollary 2.3 silently uses the true binom(n,0)=1 and is correct, so (2.9) is also inconsistent with Corollary 2.3."),
    prover_hint="refute",
    prover_note="Witness n=1, c=(0,1): gbinom at 0 = -1 while Nat.choose 1 0 = 1; norm_num."))
R.append(rv(
    claim_id="C10", confidence=0.9,
    evidence="Exact check that $W=V^{-1}HV$ has $W_{ij}=\\psi_j(c_j)/((c_j-c_i)\\psi_i(c_i))$ off-diagonal and $W_{ii}=\\sum_{k\\ne i}1/(c_i-c_k)$ for $n\\le5$:\n```\n" + L0 + "\n```\nProof route: $W_{ij}=\\psi_i'(c_j)/\\psi_i(c_i)$; for $i\\ne j$ only the $m=j$ term of (2.4) survives, giving $\\prod_{k\\ne i,j}(c_j-c_k)$, as correctly derived on l. 191.",
    passes=dict(restate="distinct c, W=V^{-1}HV; product form of W_ij for i!=j, sum of reciprocals on the diagonal.",
                attack="n=1..5, random integer nodes: matches exactly.",
                proof_steps="(HV)=i c_j^{i-1} OK; W=sum (V^{-1})_{ik}(HV)_{kj} OK; Lemma 2.1 evaluation OK (derived form l.191); psi'(c_i)/psi(c_i)=sum 1/(c_i-c_k) OK (standard, not spelled out).",
                hypothesis_ledger="distinctness: invertibility of V and nonzero denominators.",
                cross_statement="Lemma 2.1 as displayed at l. 127 gives prod_{k!=j}(c_j-c_k) for i!=j, whereas its proof (l. 191) derives prod_{k!=i,j}(c_j-c_k); Theorem 2.2's factor 1/(c_j-c_i) matches the correct l.191 version. That defect belongs to C06 and does not propagate here. Dangling refs (2.11), (2.12) are cosmetic."),
    prover_note="Show V * Wformula = H * V entrywise (Lagrange interpolation identities), or use V^{-1} as the Lagrange-coefficient matrix."))
R.append(rv(
    claim_id="C11", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.93,
    severity="critical", category="Counterexample",
    defect_location="Theorem 2.2, second (binomial) form, l. 241 (repeated in the proof, l. 269), with binom(c_n,c_0) from (2.9)",
    exact_quote="\\frac{(-1)^{j-i} \\binom{c_n}{c_i}}{c_j - c_i} \\binom{c_n}{c_j}^{-1}, & i \\neq j,",
    evidence="Using (2.8) for $0<i<n$, $(-1)^{j-i}\\binom{c_n}{c_i}/\\binom{c_n}{c_j}=\\psi_j(c_j)/\\psi_i(c_i)$, so the binomial form agrees with the product form whenever $i,j\\ne0$. But (2.9) defines $\\binom{c_n}{c_0}$ with an extra $(-1)^n$ relative to (2.8) at $i=0$, so when $n$ is odd and exactly one of $i,j$ is $0$ the binomial form has the wrong sign. Exact sympy over $n\\le5$:\n```\n" + L1 + "\n```\nWith $n=1$, $c=(0,1)$: $V=\\begin{pmatrix}1&1\\\\0&1\\end{pmatrix}$, $H=\\begin{pmatrix}0&0\\\\1&0\\end{pmatrix}$, $W=V^{-1}HV$ has $W_{01}=-1$, $W_{10}=1$ (product form agrees); binomial form $=(-1)^1\\binom{c_1}{c_0}/((1-0)\\cdot1)=(-1)(-1)=1$.",
    counterexample="n=1, c=(0,1), i=0, j=1: W_01 = -1, binomial form = +1 (also i=1, j=0: W_10 = 1 vs -1).",
    alternate_readings=["If (2.9) is ignored and the last form of (2.8) is extended to i=0, the binomial form is correct for all i!=j; but the paper explicitly defines binom(c_n,c_0) by (2.9) and cites (2.9) in the proof (l. 259), so the claim as written fails."],
    passes=dict(restate="For distinct c and all i!=j in 0..n: product form = (-1)^{j-i} binom_i/((c_j-c_i) binom_j), binom by (2.8)/(2.9).",
                attack="smallest case n=1 fails; all failures have n odd and exactly one index 0.",
                proof_steps="'Combining (2.8), (2.9) and (2.12)': OK for i,j>=1; WRONG when one index is 0 and n is odd, because of the (-1)^n in (2.9).",
                hypothesis_ledger="distinctness only.",
                cross_statement="Inconsistent with Corollary 2.3 (which uses binom(n,0)=1 and is correct) under the paper's own definition (2.9)."),
    prover_hint="refute",
    prover_note="Witness n=1, c=![0,1], i=0, j=1; both sides are explicit rationals (-1 vs 1); norm_num after unfolding gbinom and the 2x2 inverse."))
R.append(rv(
    claim_id="C12", confidence=0.95,
    evidence="$(HV)_{ij}=\\sum_k H_{ik}V_{kj}=i\\,V_{i-1,j}=i c_j^{i-1}$ for $i\\ge1$; row 0 is zero (read $0\\cdot c_j^{-1}=0$). Verified exactly in the script.",
    alternate_readings=["At i=0 the expression 0*c_j^{-1} is undefined when c_j=0; read as 0 (row 0 of H is zero)."],
    passes=dict(restate="(HV)_{ij}=i c_j^{i-1}.", attack="i=0 row, c_j=0: conventional 0.",
                proof_steps="row shift OK", hypothesis_ledger="none",
                cross_statement="consistent with H_{i,i-1}=i."),
    prover_note="Matrix.mul_apply, single nonzero term (Finset.sum_ite_eq); case i=0 separately."))
R.append(rv(
    claim_id="C13", confidence=0.9,
    evidence="Entrywise $W=V^{-1}(HV)$ with (2.3) and $(HV)_{kj}=k c_j^{k-1}$ gives the displayed sum; checked exactly (with $\\sigma_m=e_m$) for $n\\le5$, and (2.3) itself verified. The cited '(2.11)' does not exist in the text (cosmetic).",
    alternate_readings=["If sigma_{n-k} is read literally per l. 147 as the k-th elementary symmetric function (products of k arguments), (2.3) and this sum are wrong; under the standard reading sigma_m=e_m used by all the formulas it is correct."],
    passes=dict(restate="W_ij = sum_k (-1)^{n-k} k c_j^{k-1} e_{n-k}(c without c_i)/prod_{l!=i}(c_i-c_l).",
                attack="random nodes n<=5, exact.", proof_steps="matrix product OK",
                hypothesis_ledger="distinctness for V^{-1}",
                cross_statement="sigma indexing conflict at l. 87/147 vs formulas (notation.md); not a defect of this step under sigma_m=e_m."),
    prover_note="Unfold the matrix product with the explicit V^{-1} formula (2.3) as a lemma."))
R.append(rv(
    claim_id="C14", confidence=0.95,
    evidence="With $c_k=k$, $\\sum_{k<i}1/(i-k)=\\sum_{p=1}^i1/p$ and $\\sum_{k>i}1/(i-k)=-\\sum_{p=1}^{n-i}1/p$; Remark 1 is correct. $W_{ii}$ verified exactly against $V^{-1}HV$ for $n\\le5$.",
    passes=dict(restate="c_i=i: W_ii = H_i - H_{n-i}.", attack="n=1..5, all i, exact.",
                proof_steps="reindex p=i-k OK; p=k-i in the second sum OK",
                hypothesis_ledger="c_i=i distinct", cross_statement="follows from C10 diagonal (correct)."),
    prover_note="Split the range at i and reindex (Finset.sum_range_reflect)."))
R.append(rv(
    claim_id="C15", confidence=0.93,
    evidence="From the product form with $c_k=k$: $\\psi_j(j)=(-1)^{n-j}j!(n-j)!$, so $W_{ij}=\\frac{(-1)^{j-i}}{j-i}\\binom{n}{i}\\binom{n}{j}^{-1}$ with ordinary binomials ($\\binom{n}{0}=1$). Verified exactly against $V^{-1}HV$ for $n\\le5$, including $i=0$ or $j=0$:\n```\n" + L0 + "\n```\nNote: Corollary 2.3 is correct because it uses the ordinary $\\binom{n}{0}=1$; it does not follow from Theorem 2.2's binomial form with (2.9) (see C09/C11) but does follow from the product form.",
    passes=dict(restate="c_i=i, i!=j: W_ij = (-1)^{j-i} C(n,i)/((j-i) C(n,j)).",
                attack="n=1..5, all pairs incl. index 0, exact: OK.",
                proof_steps="specialization of the product form OK; specializing the paper's binomial form with (2.9) would give the wrong sign for n odd, one index 0",
                hypothesis_ledger="none",
                cross_statement="Inconsistent with the (2.9)-based binomial form of Thm 2.2, consistent with the product form."),
    prover_note="Specialize the product form; prod_{k!=j}(j-k) = (-1)^{n-j} j! (n-j)!; then Nat.choose_mul_factorial_mul_factorial."))
for r in R:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper, r["claim_id"]
json.dump({"reviews": R}, open(A + "math-audit-v5-bal/audit/adversary_B.json", "w", encoding="utf8"),
          ensure_ascii=False, indent=1)
print("ok", len(R))
