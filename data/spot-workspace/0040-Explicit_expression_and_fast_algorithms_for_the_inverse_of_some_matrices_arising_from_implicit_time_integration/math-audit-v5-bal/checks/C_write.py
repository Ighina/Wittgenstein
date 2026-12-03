import json, pathlib
base = pathlib.Path(r"C:\Users\Iacopo\Documents\Github\Wittgenstein\data\spot-workspace\0040-Explicit_expression_and_fast_algorithms_for_the_inverse_of_some_matrices_arising_from_implicit_time_integration")
paper = (base / "paper.md").read_text(encoding="utf-8")
S = "checks/C16_C23_thm24.py"
out_i = ("n=1 c=[0,1]: Thm2.4(i) literal (2.9): [False] true/claimed ratio [-1]; (ii) [False]\n"
         "n=3 c=[0,1/2,2,5]: Thm2.4(i) [False,False,False] ratio [-1,-1,-1]; (ii) [False,False,False]; (iii) True\n"
         "n=2, n=4 (two node sets): (i),(ii),(iii) all True")


def r(**k):
    d = dict(claim_id=None, outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.9, severity=None,
             category=None, defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None,
             stated_elsewhere=None, counterexample=None, checks=[S], passes={}, alternate_readings=[],
             prover_hint="prove", prover_note="", new_claim_suggested=None)
    d.update(k)
    return d


rev = []
rev.append(r(claim_id="C16", confidence=0.92,
    evidence="Exact check: $A$ built by integrating Lagrange polynomials (2.14) satisfies (2.15) for every tested node set (n=1..4). (2.14)$\\Rightarrow$(2.15) by integrating $\\theta^{k-1}=\\sum_j c_j^{k-1}l_j(\\theta)$ over $[0,c_i]$; converse since $V_n$ is invertible for distinct nodes, so the $n$ equations per row determine row $i$ of $A$ uniquely.",
    passes={"restate": "For distinct c_1..c_n, a_ij = int_0^{c_i} l_j  <=>  sum_j a_ij c_j^{k-1} = c_i^k/k (i,k=1..n).",
            "attack": "n=1..4, rational and integer nodes incl. a negative node: (2.15) True everywhere.",
            "proof_steps": "interpolation identity OK (deg k-1 <= n-1); integration OK; converse via V_n invertible OK (implicit)",
            "hypothesis_ledger": "distinctness of c_1..c_n used (Lagrange basis, V_n invertible); implied by Gauss/Radau nodes being simple zeros.",
            "cross_statement": "consistent with (2.16)."},
    prover_note="Integrate the Lagrange interpolation identity; converse from invertibility of V_n."))
rev.append(r(claim_id="C17", confidence=0.93,
    evidence="$(AV_n)_{ik}=\\sum_j a_{ij}c_j^{k-1}=c_i\\cdot c_i^{k-1}/k=(C_nV_nD_n^{-1})_{ik}$, hence $A=C_nV_nD_n^{-1}V_n^{-1}$. Script: (2.16) True for all tested node sets.",
    passes={"restate": "A V_n = C_n V_n D_n^{-1}, V_n invertible => A = C_n V_n D_n^{-1} V_n^{-1}.",
            "attack": "n=1..4 exact: True.",
            "proof_steps": "matrix form of (2.15) OK; right-multiply by V_n^{-1} OK",
            "hypothesis_ledger": "V_n invertible (distinct nodes), implicit but standard.",
            "cross_statement": "A^{-1} = V_n D_n V_n^{-1} C_n^{-1} requires c_i != 0, assumed in Thm 2.4."},
    prover_note="Entrywise (2.15) gives A*V_n = C_n*V_n*D_n^{-1}; multiply by V_n^{-1}."))

q18 = r"\left( e_1^T V_n^{-1} C_n^{-1} \right)_i &= \frac{(-1)^i}{-c_i} \begin{pmatrix} c_n \\ c_i \\ c_0 \end{pmatrix}"
q19 = r"(-A^{-1}e)_i = \frac{(-1)^i}{c_i} \begin{pmatrix} c_n \\ c_0 \\ c_i \end{pmatrix}"
common = ("The 3-row symbol is never defined; the only reading compatible with the proof ('Combining (2.16), (2.19), and Theorem 2.2') is $\\binom{c_n}{c_a}/\\binom{c_n}{c_b}$ from Theorem 2.2's binomial form, with $\\binom{c_n}{c_0}$ given by (2.9). "
          "Write $P_i=\\prod_{k\\ne i}(c_i-c_k)$, $Q=\\prod_{k<n}(c_n-c_k)$. (2.9) gives $\\binom{c_n}{c_0}=(-1)^nQ/\\prod_{k=1}^n(c_k-c_0)=Q/P_0$, whereas the general formula (2.8) at $i=0$ gives $Q/((-1)^nP_0)$: (2.9) carries a spurious $(-1)^n$ (with $c_k=k$ it gives $(-1)^n\\neq\\binom n0$). "
          "Hence Theorem 2.2's binomial form fails by $(-1)^n$ whenever exactly one index is 0, and Theorem 2.4 (i),(ii), whose entries are $W_{i0}$ and $W_{0i}$, inherit the sign error for odd $n$. ")
rev.append(r(claim_id="C18", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.82, severity="critical",
    category="Cross-statement inconsistency",
    defect_location="Theorem 2.4, first formula (l. 349); root cause is definition (2.9) of binom(c_n,c_0) (l. 217) used through Theorem 2.2's binomial form",
    exact_quote=q18,
    evidence=common + "True value: $(e_1^TV_n^{-1}C_n^{-1})_i=(W^T)_{0i}=W_{i0}=-P_0/(c_iP_i)$; claimed value $=(-1)^n\\cdot$ true value.\n\nMinimal witness $n=1$, $c_0=0,c_1=1$ (backward Euler, $A=(1)$): LHS $=1/c_1=1$; RHS $=\\frac{-1}{-1}\\binom{1}{c_1}/\\binom{1}{c_0}=1/(-1)=-1$.\n\nScript output:\n```\n" + out_i + "\n```",
    counterexample="n=1, c_0=0, c_1=1: LHS = 1, RHS = -1. Also n=3, c=(0,1/2,2,5): every entry off by factor -1.",
    passes={"restate": "For c_0=0, distinct nonzero c_1..c_n: (e_1^T V_n^{-1} C_n^{-1})_i = ((-1)^i/(-c_i)) * binom(c_n,c_i)/binom(c_n,c_0), binom via (2.8)/(2.9).",
            "attack": "exact computation n=1..4: holds for even n, fails by factor -1 for odd n.",
            "proof_steps": "(2.17),(2.18 first part),(2.19) OK; first-row block = e_1^T D_n V_n^{-1}C_n^{-1} = e_1^T V_n^{-1}C_n^{-1} OK; translation to binomial form via Thm 2.2 WRONG for odd n because of (2.9).",
            "hypothesis_ledger": "c_0=0 used in (2.17); c_i!=0 for C_n^{-1}; distinctness for V_n^{-1}. Not a missing hypothesis: the defect is a sign.",
            "cross_statement": "(2.9) inconsistent with (2.8) at i=0 and with the claim that c_k=k recovers binom(n,i) (gives (-1)^n at i=0)."},
    alternate_readings=["3-row symbol = ratio with binom(c_n,c_0) from (2.9): fails for odd n.",
                        "3-row symbol = ratio with binom(c_n,c_0) := (2.8) extended to i=0 (i.e. (2.9) without (-1)^n): true for all n.",
                        "3-row symbol = some unstated new object: unverifiable; the paper never defines it."],
    prover_hint="refute",
    prover_note="Under the (2.9) reading take n=1, c=(0,1): LHS=1, RHS=-1; under the (2.8)-at-0 reading it is provable via W_{i0}=-P_0/(c_i P_i)."))
rev.append(r(claim_id="C19", outcome="COUNTEREXAMPLE", error_detected=True, confidence=0.82, severity="critical",
    category="Cross-statement inconsistency",
    defect_location="Theorem 2.4, second formula (l. 350); root cause (2.9) (l. 217)",
    exact_quote=q19,
    evidence=common + "True value: block (2,1) of (2.19) is $-V_nD_nV_n^{-1}C_n^{-1}e=-A^{-1}e$, equal to $W_{0i}=P_i/(c_iP_0)$; claimed value $=(-1)^n\\cdot$ true value.\n\nWitness $n=1$, $c=(0,1)$: $A=(1)$, $-A^{-1}e=-1$; RHS $=\\frac{-1}{1}\\binom{1}{c_0}/\\binom{1}{c_1}=(-1)(-1)=1$.\n\nScript output:\n```\n" + out_i + "\n```",
    counterexample="n=1, c_0=0, c_1=1: -A^{-1}e = -1, claimed 1.",
    passes={"restate": "(-A^{-1}e)_i = ((-1)^i/c_i) binom(c_n,c_0)/binom(c_n,c_i).",
            "attack": "exact n=1..4: fails by factor -1 for odd n, holds for even n.",
            "proof_steps": "-A^{-1}e = -V_n D_n V_n^{-1} C_n^{-1} e = block (2,1) of W^T OK (uses (2.16)); binomial translation WRONG for odd n via (2.9).",
            "hypothesis_ledger": "as C18.",
            "cross_statement": "same root cause as C18 / C11 (i or j = 0)."},
    alternate_readings=["(2.9) reading: fails for odd n.", "(2.8)-extended-to-0 reading: true."],
    prover_hint="refute",
    prover_note="n=1, c=(0,1): A=(1), -A^{-1}e=-1 but formula gives +1 (binom(c_n,c_0) from (2.9))."))
rev.append(r(claim_id="C20", confidence=0.88,
    evidence="$A^{-1}=V_nD_nV_n^{-1}C_n^{-1}$ = (2,2) block of (2.19) = $W_n^T$, so $(A^{-1})_{ij}=W_{ji}$. For $i\\ne j$ (both in $1..n$) Theorem 2.2 gives $W_{ji}=\\frac{1}{c_i-c_j}P_i/P_j=\\frac{(-1)^{i-j}}{c_i-c_j}\\binom{c_n}{c_j}/\\binom{c_n}{c_i}$; only (2.8) and $\\binom{c_n}{c_n}=1$ (which agrees with (2.8) at $i=n$) are used, so the (2.9) sign defect does not reach this part. The diagonal $\\sum_{k=0,k\\ne i}^n 1/(c_i-c_k)$ includes the $k=0$ term $1/c_i$. Script: (iii) True and $A^{-1}=W_n^T$ True for n=1..4 (5 node sets, exact).",
    passes={"restate": "(A^{-1})_{ij} = (-1)^{i-j}/(c_i-c_j) * binom(c_n,c_j)/binom(c_n,c_i) (i!=j), sum_{k=0,k!=i}^n 1/(c_i-c_k) (i=j), c_0=0.",
            "attack": "exact n=1..4 incl. negative and non-monotone nodes: True.",
            "proof_steps": "(2.16) inversion OK (c_i!=0); (2.17)-(2.19) OK (modulo C_n/D_n typo in (2.18), see C22); transpose index orientation OK.",
            "hypothesis_ledger": "c_0=0 (2.17); c_i!=0 (C_n^{-1}); distinct (V_n^{-1}, Thm 2.2). Real-ness not needed.",
            "cross_statement": "3-row symbol undefined; read as ratio (notation.md). Indices i,j>=1 avoid (2.9)'s i=0 case."},
    alternate_readings=["3-row symbol as binom ratio: true.", "undefined new object: unverifiable."],
    prover_note="Show A^{-1} = (V^{-1}HV)^T restricted to indices 1..n, then use Theorem 2.2's product form; binomial ratio reduces to P_i/P_j by (2.8)."))
rev.append(r(claim_id="C21", confidence=0.93,
    evidence="With $c_0=0$, row 0 of $V^T$ is $(1,0,\\dots,0)$ and rows $1..n$ are $(1,c_i,\\dots,c_i^n)=(1,(C_nV_n)_{i\\cdot})$; block lower-triangular inverse $[[1,0],[-M^{-1}e,M^{-1}]]$ with $M^{-1}=V_n^{-1}C_n^{-1}$. Script: both equalities of (2.17) True, n=1..4. (Bold $c_0$ overloads scalar $c_0$; notational only.)",
    passes={"restate": "V^T=[[1,0],[e,C_nV_n]], V^{-T}=[[1,0],[-V_n^{-1}C_n^{-1}e, V_n^{-1}C_n^{-1}]].",
            "attack": "exact n=1..4 True.", "proof_steps": "block structure OK; block inverse OK",
            "hypothesis_ledger": "c_0=0, c_i!=0, distinct.", "cross_statement": "OK"},
    prover_note="Block lower-triangular inverse; check by multiplication."))
q22 = r"H^T = F \begin{pmatrix} 0 & c_0^T \\ c_0 & C_n \end{pmatrix}"
rev.append(r(claim_id="C22", outcome="PROOF_DEFECT", error_detected=True, confidence=0.9, severity="minor",
    category="Algebraic manipulation",
    defect_location="(2.18), second equation (l. 378)", exact_quote=q22,
    evidence="$H^T$ has superdiagonal entries $(H^T)_{k-1,k}=k$, $k=1..n$. $F\\,\\mathrm{diag}(0,d_1,\\dots,d_n)$ has superdiagonal entries $d_k$, so the factor must be $\\mathrm{diag}(0,D_n)$, not $\\mathrm{diag}(0,C_n)$. Script: 'H^T=F diag(0,C_n)' False for c=(0,1/3,1), (0,1/2,2,5), (0,-2,3/7,5,11/2) (true only when $c_i=i$); 'H^T=F diag(0,D_n)' True in all cases. The first identity $V^TF=[[0,e_1^T],[0,V_n]]$ is correct. The next display (2.19) silently uses $D_n$, so Theorem 2.4 survives; local repair $C_n\\to D_n$.",
    counterexample="n=2, c=(0,1/3,1): F diag(0,1/3,1) has superdiagonal (1/3,1) but H^T has superdiagonal (1,2).",
    passes={"restate": "V^T F = [[0,e_1^T],[0,V_n]] and H^T = F diag(0,C_n).",
            "attack": "exact: first true, second false unless c_i=i.",
            "proof_steps": "V^T F: OK; H^T factorisation: WRONG (C_n should be D_n)",
            "hypothesis_ledger": "c_0=0 for the first identity.",
            "cross_statement": "(2.19) uses D_n, contradicting (2.18) as printed; the derivation is correct with D_n."},
    prover_hint="refute",
    prover_note="n=2, c=(0,1/3,1): compare superdiagonals; the D_n version is provable entrywise."))
rev.append(r(claim_id="C23", confidence=0.9,
    evidence="$W^T=(V^{-1}HV)^T=V^TH^TV^{-T}$; with $H^T=F\\,\\mathrm{diag}(0,D_n)$ (the correct version of (2.18)), block multiplication gives (2.19). Script: (2.19) equals $W^T$ exactly for n=1..4. The cited (2.18) carries the $C_n$ typo, but (2.19) uses $D_n$ and is correct; defect reported on C22.",
    passes={"restate": "W^T = [[-e_1^T D_n X e, e_1^T D_n X],[-V_n D_n X e, V_n D_n X]], X = V_n^{-1}C_n^{-1}.",
            "attack": "exact n=1..4 True.",
            "proof_steps": "transpose OK; substitution of (2.18) GAP (uses D_n, not C_n as printed); block products OK",
            "hypothesis_ledger": "c_0=0, c_i!=0, distinct.",
            "cross_statement": "inconsistent with printed (2.18) (C22), consistent with the true H^T."},
    prover_note="Direct block computation with H^T = F diag(0, D_n), or entrywise against V^{-1}HV."))
for x in rev:
    if x["exact_quote"]:
        assert x["exact_quote"] in paper, x["claim_id"]
(base / "math-audit-v5-bal/audit/adversary_C.json").write_text(json.dumps({"reviews": rev}, indent=1, ensure_ascii=False), encoding="utf-8")
print("ok", len(rev))
