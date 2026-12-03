import json, sys
D = sys.argv[1]
chk = ["checks/E_section3_formulas.py"]
out = ("Script output: `C28,C29,C30,C32,C33,C34,C35 all hold on 18 of 18 random exact instances (n=1..6)`; "
       "`c_i=i n=4: all True`.")


def rv(cid, conf, ev, passes, hint, note, alt=None, checks=chk):
    return {"claim_id": cid, "outcome": "NO_DEFECT_FOUND", "error_detected": False, "confidence": conf,
            "severity": None, "category": None, "defect_location": None, "exact_quote": None,
            "evidence": ev, "missing_hypothesis": None, "stated_elsewhere": None, "counterexample": None,
            "checks": checks, "passes": passes, "alternate_readings": alt or [], "prover_hint": hint,
            "prover_note": note, "new_claim_suggested": None}


R = []
R.append(rv("C28", 0.95,
    "The recurrence builds the coefficient vectors of $\\prod_{k=0}^{m}(x-c_k)$: if $\\beta_{m,\\cdot}$ are the "
    "coefficients of $\\prod_{k<m}(x-c_k)$, multiplying by $(x-c_m)$ gives exactly "
    "$\\beta_{m+1,i}=\\beta_{m,i-1}-c_m\\beta_{m,i}$ ($0\\le i\\le m$) with leading coefficient 1. Base "
    "$\\beta_{1,\\cdot}=(-c_0,1)$; after $m=n$ one has $\\varphi$, so $a_k=\\beta_{n+1,k}$, $0\\le k\\le n+1$. "
    "Index ranges are consistent ($\\beta_{m,-1}=0$ covers $i=0$). " + out,
    {"restate": "For c_0..c_n, the recurrence yields a_k = coefficient of x^k in prod_k (x-c_k).",
     "attack": "n=1..6 random exact rationals and c_i=i: all match.",
     "proof_steps": "No proof given; induction on m is immediate (OK).",
     "hypothesis_ledger": "Distinctness not needed.",
     "cross_statement": "Consistent with (2.1)-(2.2) under sigma_m = e_m."},
    "prove", "Induction on m: beta_{m+1} = coefficients of (x - c_m) * prod_{k<m}(x - c_k)."))
R.append(rv("C29", 0.95,
    "From $\\varphi=(x-c_i)\\psi_i$, comparing coefficients: $a_{k+1}=b_k-c_ib_{k+1}$, i.e. "
    "$b_k=a_{k+1}+c_ib_{k+1}$ with $b_{n+1}=0$ (so $b_n=a_{n+1}=1$). Verified for every $i$ in each instance, "
    "and Horner on $b$ reproduces $\\prod_{k\\ne i}(c_i-c_k)$. " + out,
    {"restate": "b_k (k=n..0) from the backward recurrence are the coefficients of psi_i = phi/(x-c_i).",
     "attack": "Exact check for all i, n=1..6.",
     "proof_steps": "Synthetic division; OK.",
     "hypothesis_ledger": "Uses phi(c_i)=0 (exact division), automatic.",
     "cross_statement": "Matches (2.5)."},
    "prove", "Coefficient comparison in phi = (x - c_i) * psi_i, downward induction on k."))
R.append(rv("C30", 0.93,
    "Independent derivation: row $i$ of $V^{-1}$ holds the coefficients of the Lagrange basis "
    "$l_i=\\psi_i/\\psi_i(c_i)$ and $(HV)_{kj}=k c_j^{k-1}$, so $W_{ij}=l_i'(c_j)$. For $j\\ne i$, "
    "$\\psi_i'(c_j)=\\prod_{k\\ne i,j}(c_j-c_k)=\\psi_j(c_j)/(c_j-c_i)$; for $j=i$, "
    "$l_i'(c_i)=\\sum_{k\\ne i}1/(c_i-c_k)$. Exact comparison with $V^{-1}HV$ computed by sympy agrees. " + out,
    {"restate": "W_ij = psi_j(c_j)/((c_j-c_i) psi_i(c_i)) for i!=j, W_ii = sum_{k!=i} 1/(c_i-c_k).",
     "attack": "Exact V^{-1}HV vs (3.1) on 18 random instances and c_i=i.",
     "proof_steps": "Restates Theorem 2.2; OK.",
     "hypothesis_ledger": "Distinct nodes (A1) for V invertible and nonzero denominators.",
     "cross_statement": "psi is overloaded: psi in (2.5) depends on i; here psi(c_j) must mean psi_j(c_j), "
                        "same convention as (3.3)-(3.4)."},
    "prove", "W_ij = l_i'(c_j) with l_i the Lagrange basis polynomial.",
    alt=["Literal: psi = psi_i fixed from (2.5); then psi(c_j)=0 for j!=i and (3.1) degenerates -- "
         "uncharitable, rejected.",
         "Charitable: psi(c_j) := psi_j(c_j) = prod_{k!=j}(c_j-c_k); claim holds."]))
R.append(rv("C31", 0.55,
    "Algorithm 3.1's listing is not in the text, so the count cannot be checked exactly. A natural tally: "
    "$\\beta$ recurrence $\\approx n^2+n$; $b_k$ for each of the $n+1$ indices $i$: $2n(n+1)$; Horner for "
    "$\\psi_i(c_i)$: $2n(n+1)$; off-diagonal $W_{ij}$ (subtract, divide, divide): $3n(n+1)$; diagonals "
    "(subtract, reciprocal, add): $\\approx(3n-1)(n+1)$. Total $\\approx 11n^2+10n-1$, agreeing with the stated "
    "$11n^2+12n$ in the leading term; the linear term depends on unstated conventions. No specific defect.",
    {"restate": "Algorithm 3.1 uses 11n^2+12n flops.",
     "attack": "Reconstructed count gives 11n^2 + O(n), consistent.",
     "proof_steps": "No proof; listing absent (GAP, convention-dependent).",
     "hypothesis_ledger": "n/a",
     "cross_statement": "Consistent with the O(n^2) claims of the introduction."},
    "unclear", "Not formalisable without the algorithm listing; leading term 11n^2 is reproducible.",
    checks=[]))
R.append(rv("C32", 0.9,
    "$G_{ik}=c_i-c_k$ for $k\\ne i$ and $G_{ii}=1$, so $\\prod_{k=0}^nG_{ik}=\\prod_{k\\ne i}(c_i-c_k)$; "
    "verified exactly. The cost $(n+1)^2$ counts the diagonal entries; the off-diagonal subtractions are "
    "$n(n+1)$. Note for the orchestrator (outside this batch): summing the stated component costs, Algorithm 3.2 "
    "gives $(n+1)^2+(2n^2+4n)+n\\,(g)+(n^2+n)+(3n^2+7n)=7n^2+15n+1$ (stated $7n^2+15n$), while Algorithm 3.3 "
    "gives $(n+1)^2+2n^2+(n^2+n)+(3n^2+7n)=7n^2+10n+1$ vs stated $7n^2+9n$; the two totals use different costs "
    "for $G$ ($(n+1)^2$ vs $n^2+n$). Lower-order counting-convention discrepancy only. " + out,
    {"restate": "psi_i(c_i) = prod_k G_ik; computing G costs (n+1)^2.",
     "attack": "Exact check; n=1 fine.",
     "proof_steps": "G_ii=1; OK.",
     "hypothesis_ledger": "None needed for the identity.",
     "cross_statement": "G cost (n+1)^2 vs the n^2+n implied by Algorithm 3.3's total 7n^2+9n: lower-order "
                        "inconsistency (claims outside batch)."},
    "prove", "Split the product at k = i; G_ii = 1."))
R.append(rv("C33", 0.85,
    "Off-diagonal: substitute $\\widetilde W_{ij}=\\psi_j(c_j)/\\psi_i(c_i)$ into (3.1). Diagonal: "
    "$G_{ik}=c_i-c_k$ for $k\\ne i$. Verified exactly against $V^{-1}HV$. The cost $3n^2+7n$ is "
    "convention-dependent (subtract+divide off-diagonal and reciprocal+add on the diagonal give $4n^2+3n-1$; "
    "reusing $c_j-c_i=G_{ji}$ gives $3n^2+2n-1$); the stated figure lies within these lower-order variations. " + out,
    {"restate": "W_ij = W~_ij/(c_j-c_i) (i!=j), W_ii = sum_{k!=i} 1/G_ik; cost 3n^2+7n.",
     "attack": "Exact identity check; cost reconstructed only up to O(n).",
     "proof_steps": "Substitution; OK.",
     "hypothesis_ledger": "Distinct nodes.",
     "cross_statement": "Consistent with (3.1), (3.3), (3.4)."},
    "prove", "Direct substitution of (3.3)/(3.4) into (3.1)."))
R.append(rv("C34", 0.95,
    "$\\prod_k G_{jk}=\\psi_j(c_j)$ and $\\prod_kG_{0k}=\\psi_0(c_0)\\ne0$ by (3.3); ratio of products equals "
    "product of ratios since all $G_{0k}\\ne0$ (distinct nodes). $j=0$ gives 1. " + out,
    {"restate": "W~_0j = prod_k G_jk/G_0k, 0<=j<=n.",
     "attack": "Exact check incl. j=0.",
     "proof_steps": "OK.",
     "hypothesis_ledger": "G_0k != 0 needs distinct nodes (A1).",
     "cross_statement": "Consistent with (3.3)."},
    "prove", "Rewrite via (3.3); G_0k nonzero."))
R.append(rv("C35", 0.95,
    "$g_i=1/\\widetilde W_{0i}=\\psi_0(c_0)/\\psi_i(c_i)$, so $\\widetilde W_{0j}g_i=\\psi_j(c_j)/\\psi_i(c_i)"
    "=\\widetilde W_{ij}$; $n$ rows by $n+1$ columns gives $n^2+n$ multiplications. " + out,
    {"restate": "W~_ij = W~_0j g_i, 1<=i<=n, 0<=j<=n; cost n^2+n.",
     "attack": "Exact check.",
     "proof_steps": "Telescoping; OK.",
     "hypothesis_ledger": "psi_i(c_i) != 0 (A1).",
     "cross_statement": "Consistent with (3.4), (3.6), (3.7)."},
    "prove", "Field identity a/b = (a/c)(c/b) with all psi nonzero."))
json.dump({"reviews": R}, open(D + "/audit/adversary_E.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(R))
