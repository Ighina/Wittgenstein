import json, sys
A = sys.argv[1]
P = A + "/../paper.md"
paper = open(P, encoding="utf8").read()
q24 = r"N = D_n (V_n D_n V_n^{-1} D_n^{-1}) D_n^{-1} + D_n^{-1},"
q25 = r"i.e., the inverse of IRK matrix and BIM matrix is exactly \( W_n^T \) if \( c_i \) (\( 1 \leq i \leq n \)) are"
for q in (q24, q25):
    assert q in paper, q
chk1 = "checks/D_C24_C25_C27_bim_irk.py"
chk2 = "checks/D_C26_C40_nodes_singular.py"
out1 = ("n=1..4 (c_i=i): A^-1==W_n^T: True; N==W_n^T: False; N==A^-1: False. "
        "n=2: W_n^T=[[0,1/2],[-2,3/2]], N=[[1,1/4],[-4,2]], A=[[3/2,-1/2],[2,0]]")
R = []
R.append(dict(
    claim_id="C24", outcome="PROOF_DEFECT", error_detected=True, confidence=0.8, severity="critical",
    category="Cross-statement inconsistency",
    defect_location="Sec. 2.2, display after Remark 2 (l. 403), BIM inverse N",
    exact_quote=q24,
    evidence=("With $c_i=i$ we have $C_n=D_n$, so by (2.16) $A^{-1}=V_nD_nV_n^{-1}D_n^{-1}$, which by (2.19)/Theorem 2.4 is $W_n^T$. "
              "The displayed $N=D_n(V_nD_nV_n^{-1}D_n^{-1})D_n^{-1}+D_n^{-1}=D_nW_n^TD_n^{-1}+D_n^{-1}$ is not $W_n^T$: "
              "the diagonal is shifted by $1/i$ and the off-diagonals are scaled by $i/j$. "
              "Exact computation (`" + chk1 + "`): " + out1 + ". "
              "The paper says three times that the BIM inverse is $W_n^T$ (l. 31 'exactly $W_n^T$ if ... $c_i=i$', "
              "l. 92 'BIM matrix is exactly the submatrix of $W$', l. 605 'include the well-known fully IRK and BIM "
              "matrices as special cases'), and only l. 403 gives an explicit BIM inverse, which differs from $W_n^T$. "
              "Either the BIM matrix is the collocation matrix (2.14) with $c_i=i$, whose inverse is $W_n^T\\ne N$, "
              "or its inverse is $N$, in which case the claim that it is $W_n^T$ is false. The paper never defines "
              "the BIM matrix, so we cannot tell which one is wrong. Both cannot hold, since $N\\ne W_n^T$ for every "
              "$n\\ge1$ (for $n=1$: $N=2$, $W_1^T=1$)."),
    missing_hypothesis=None, stated_elsewhere=None,
    counterexample="n=1, c_0=0, c_1=1: W_1^T=(1)=A^{-1} (A=(1)), but N=1*1*1+1=2.",
    checks=[chk1],
    passes=dict(
        restate="With c_i=i (1<=i<=n), the BIM matrix of [17] has inverse N = D_n(V_nD_nV_n^{-1}D_n^{-1})D_n^{-1}+D_n^{-1}. The claim is cited, the BIM matrix is never defined, and no proof is given.",
        attack="Compared N with W_n^T (claimed BIM inverse, l.31) and with the inverse of the (2.14) matrix at c_i=i. N differs from both for n=1..4 (exact).",
        proof_steps="no proof (cited [17]); identity N = D_n W_n^T D_n^{-1} + D_n^{-1}, using W_n^T = V_nD_nV_n^{-1}C_n^{-1} with C_n=D_n: OK",
        hypothesis_ledger="c_i=i, which makes C_n=D_n. The BIM matrix is undefined in the paper.",
        cross_statement="Contradicts the intro (l.31), the outline (l.92) and the conclusion (l.605), which say the BIM inverse is W_n^T or a submatrix of W."),
    alternate_readings=[
        "BIM matrix = (2.14) with c_i=i: the inverse is W_n^T, so N at l.403 is wrong.",
        "BIM matrix is some other matrix with inverse N: l.403 may be right, but then the claim that the BIM inverse is W_n^T (C25) is false. Under both readings the paper is inconsistent."],
    prover_hint="refute",
    prover_note="Formalise 'N = W_n^T' (or N*A = I with A from (2.16), c_i=i). It fails at n=1: N=2, W_1^T=1.",
    new_claim_suggested=None))
R.append(dict(
    claim_id="C25", outcome="PROOF_DEFECT", error_detected=True, confidence=0.72, severity="minor",
    category="Cross-statement inconsistency",
    defect_location="Introduction, l. 30-32 (BIM half of the claim), vs. l. 403",
    exact_quote=q25,
    evidence=("IRK half: correct. By Theorem 2.4 / (2.16)+(2.19), $A^{-1}=V_nD_nV_n^{-1}C_n^{-1}=W_n^T$ for any "
              "distinct nonzero $c_1..c_n$ with $c_0=0$. Checked exactly for $c_i=i$, $n\\le4$, and for Gauss nodes "
              "$n\\le3$ (`" + chk1 + "`, residual 0). "
              "BIM half: the paper never proves it. Sec. 2.2 only cites [17] for the BIM inverse $N$ (l. 403), and "
              "$N=D_nW_n^TD_n^{-1}+D_n^{-1}\\ne W_n^T$ (e.g. $n=1$: $N=2$, $W_1^T=1$). So the claimed 'we prove ... "
              "BIM matrix is exactly $W_n^T$' is not proved, and it contradicts the only explicit BIM inverse in the paper. "
              "Secondary points (not findings under the charitable reading): the claim needs $c_0=0$, since $W_n$ "
              "depends on $c_0$ while $A$ does not; this is stated in Theorem 2.4. 'Zeros of the Legendre polynomials' "
              "must mean the shifted ones (Remark 2): for odd $n$ the unshifted $P_n$ has the zero $0=c_0$ ($P_3$ "
              "zeros: $0,\\pm\\sqrt{15}/5$), which breaks distinctness and makes $A$ singular. Radau IIA nodes are also "
              "covered by Theorem 2.4 but not mentioned."),
    missing_hypothesis=None,
    stated_elsewhere="c_0 = 0 and shifted Legendre are stated in Theorem 2.4 (l. 345) and Remark 2 (l. 398)",
    counterexample="BIM part: n=1, c_1=1: the inverse given at l.403 is N=2, not W_1^T=1.",
    checks=[chk1],
    passes=dict(
        restate="(a) For c_0=0 and c_1..c_n the (shifted) Gauss nodes, A^{-1}=W_n^T. (b) For c_i=i, (BIM matrix)^{-1}=W_n^T.",
        attack="(a) holds exactly in the tests. (b) disagrees with l.403's N for every n tested.",
        proof_steps="(a) Theorem 2.4: OK, numerically confirmed. (b) no proof in the paper; it rests on [17] via l.403, which gives a different matrix: WRONG/GAP",
        hypothesis_ledger="c_0=0 is implicit (needed); shifted Legendre is implicit (needed for odd n).",
        cross_statement="Conflicts with C24 (l.403). The IRK part is consistent with C20/C27."),
    alternate_readings=[
        "If the BIM matrix is (2.14) with c_i=i, then (b) is true and C24 is the erroneous statement. The defect is then located at C24, and C25 is only unsupported because the BIM matrix is never defined."],
    prover_hint="unclear",
    prover_note="Prove the IRK part from (2.16)+(2.19) with c_0=0. For BIM, take the matrix as (2.14) with c_i=i; then it reduces to the IRK part, but it conflicts with N at l.403.",
    new_claim_suggested=None))
R.append(dict(
    claim_id="C26", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.75, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("Gauss nodes = zeros of $\\frac{d^n}{dx^n}(x^n(x-1)^n)$: correct (shifted Legendre). "
              "Radau IIA: the printed $\\frac{d^n}{dx^{n-1}}$ is ill-formed (also at l. 554). Under the reading "
              "$d^{n-1}/dx^{n-1}$ the zeros are the Radau IIA nodes ($n=2$: $1/3, 1$; $n=3$: $(4\\mp\\sqrt6)/10, 1$), "
              "matching the known values (`" + chk2 + "`). The reading $d^n/dx^n$ gives a degree $n-1$ polynomial "
              "with only $n-1$ zeros ($n=2$: $2/3$), so it cannot be meant. This is a typo in the derivative order "
              "with a single sensible reading, not a mathematical error. The formaliser should use $d^{n-1}/dx^{n-1}$."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[chk2],
    passes=dict(
        restate="c_1..c_n are the zeros of P_n^*(x) (Gauss) or of D^{n-1}[x^{n-1}(x-1)^n] (Radau IIA); a_ij = int_0^{c_i} l_j.",
        attack="Computed the zeros for n=2,3 under both readings.",
        proof_steps="definition/standard [11]: OK",
        hypothesis_ledger="n/a",
        cross_statement="The same typo appears at l.554 (Example 2). Tables use the Mathematica Radau IIA coefficients, consistent with the d^{n-1} reading."),
    alternate_readings=["d^{n-1}/dx^{n-1}: correct", "d^n/dx^n: yields n-1 nodes, nonsensical"],
    prover_hint="prove",
    prover_note="Read the Radau IIA derivative as order n-1. x=1 is a zero because (x-1)^n has multiplicity n.",
    new_claim_suggested=None))
R.append(dict(
    claim_id="C27", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.88, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("Shifted Legendre zeros are distinct and lie in $(0,1)$, so they are nonzero and distinct from $c_0=0$, "
              "as Theorem 2.4 requires. Then $A^{-1}=W_n^T$ is given by Theorem 2.2's explicit formula. "
              "Exact/high-precision check for Gauss nodes $n=1,2,3$: $\\max|A^{-1}-W_n^T|=0$ (to $10^{-160}$) "
              "(`" + chk1 + "`). Possible issues inside Theorem 2.4's own block derivation ((2.18) writes $C_n$, "
              "(2.19) uses $D_n$) belong to C20/C22. The final identity $A^{-1}=W_n^T$ holds."),
    missing_hypothesis=None, stated_elsewhere="c_0 = 0 from Theorem 2.4 (l. 345)", counterexample=None, checks=[chk1],
    passes=dict(
        restate="With c_0=0 and c_1..c_n the zeros of P_n(2x-1), A^{-1} (Gauss) is explicit via Theorem 2.4.",
        attack="Checked numerically for n=1..3.",
        proof_steps="apply Thm 2.4; check its hypotheses (distinct, nonzero): OK",
        hypothesis_ledger="distinct and nonzero: satisfied by the shifted Legendre zeros in (0,1)",
        cross_statement="consistent with C20; see C25 for the 'Legendre' vs 'shifted Legendre' wording"),
    alternate_readings=[], prover_hint="prove",
    prover_note="Corollary of A^{-1}=V_nD_nV_n^{-1}C_n^{-1} and Theorem 2.2. The nodes only need to be distinct and nonzero.",
    new_claim_suggested=None))
R.append(dict(
    claim_id="C40", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.97, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("$H$ is strictly lower triangular, so it is nilpotent and $\\det H=0$. Hence $\\det W=\\det(V^{-1}HV)=0$. "
              "Exact check for $n=1..4$ with random distinct $c$: $\\det W=0$, $W^{n+1}=0$, rank $n$ (`" + chk2 + "`)."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[chk2],
    passes=dict(
        restate="For distinct c_0..c_n, W=V^{-1}HV is singular.",
        attack="random instances: det 0",
        proof_steps="similarity preserves det: OK",
        hypothesis_ledger="distinctness gives V invertible",
        cross_statement="consistent"),
    alternate_readings=[], prover_hint="prove",
    prover_note="det(V^{-1}HV) = det H = 0; H is strictly lower triangular (Matrix.det_of_lowerTriangular).",
    new_claim_suggested=None))
R.append(dict(
    claim_id="C41", outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None, category=None,
    defect_location=None, exact_quote=None,
    evidence=("Evaluated entry by entry, each off-diagonal entry of Theorem 2.2 is a ratio of two products of $n$ "
              "factors, and each diagonal entry is a sum of $n$ terms. That gives $(n+1)^2\\cdot O(n)=O(n^3)$, so the "
              "upper bound is true. Note: if $\\prod_{k\\ne i}(c_i-c_k)$ is precomputed once per $i$, the same formula "
              "costs $O(n^2)$ (this is (3.1)/Algorithm 3.2). So 'requires $O(n^3)$' describes naive evaluation, not a "
              "lower bound. This is a remark about wording, not a defect."),
    missing_hypothesis=None, stated_elsewhere=None, counterexample=None, checks=[],
    passes=dict(
        restate="Naive evaluation of the explicit formula for all (n+1)^2 entries costs O(n^3) operations.",
        attack="O(n^3) is an upper bound; the precomputation variant shows it is not tight",
        proof_steps="count: OK", hypothesis_ledger="n/a",
        cross_statement="Consistent with Sec. 3, where reuse of psi(c_i) gives O(n^2)."),
    alternate_readings=[
        "As an upper bound on naive evaluation: true.",
        "As a lower bound for any use of the formula: false, since precomputing psi(c_i) gives O(n^2), but this reading is uncharitable."],
    prover_hint="unclear",
    prover_note="No cost model in Mathlib; check informally by operation count.",
    new_claim_suggested=None))
json.dump({"reviews": R}, open(A + "/audit/adversary_D.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("ok", len(R))
